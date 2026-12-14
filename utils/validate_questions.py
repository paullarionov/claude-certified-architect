#!/usr/bin/env python3
"""Validate exams/<exam>/questions.<lang>.json files (format: exams/questions.schema.json).

Errors fail the run; warnings point at things a reviewer should look at.
Usage: python3 utils/validate_questions.py [--urls] [files...]   (default: exams/*/questions.*.json)
  --urls  also requests every source URL once and requires HTTP 200; where the page is served as
          markdown, every cited section must still be a heading, which is how a changed doc page
          gets noticed (needs network)
"""
import json
import re
import sys
import time
import urllib.request
from collections import Counter
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

LETTERS = ("A", "B", "C", "D")
OFFICIAL_HOSTS = (
    "platform.claude.com", "docs.claude.com", "code.claude.com", "docs.anthropic.com",
    "support.claude.com", "claude.com", "www.claude.com", "anthropic.com", "www.anthropic.com",
    "modelcontextprotocol.io", "anthropic.skilljar.com", "academy.claude.com", "cc.sj-cdn.net",
)
OFFICIAL_GITHUB = ("anthropics", "modelcontextprotocol")
# These hosts serve every page as markdown at <url>.md, which is what the section check reads.
MARKDOWN_HOSTS = ("platform.claude.com", "docs.claude.com", "code.claude.com", "modelcontextprotocol.io")
QUESTION_KEYS = {"id", "domain", "scenario", "question", "options", "answer",
                 "explanations", "sources", "verified_on", "status", "volatile"}
TOP_KEYS = {"exam", "title", "lang", "blueprint", "questions"}


def official(url):
    u = urlparse(url)
    if u.scheme != "https":
        return False
    if u.netloc == "github.com":
        return u.path.strip("/").split("/")[0] in OFFICIAL_GITHUB
    return u.netloc in OFFICIAL_HOSTS


def is_date(s):
    try:
        date.fromisoformat(s)
        return True
    except (TypeError, ValueError):
        return False


def check(data, path):
    errors, warnings = [], []
    err, warn = errors.append, warnings.append

    if set(data) != TOP_KEYS:
        err(f"top-level keys must be {sorted(TOP_KEYS)}")
    exam = data.get("exam", "")
    if not re.fullmatch(r"[a-z]{4}-[fp]", exam):
        err(f"bad exam code {exam!r}")
    if path.parent.name != exam or not re.fullmatch(r"questions\.[a-z]{2}(-[a-z]{2})?\.json", path.name):
        err(f"file must be exams/{exam}/questions.<lang>.json")
    elif path.name != f"questions.{data.get('lang')}.json":
        err("file name language must match lang")
    if not data.get("title") or not re.fullmatch(r"[a-z]{2}(-[a-z]{2})?", str(data.get("lang", ""))):
        err("title and lang are required")

    bp = data.get("blueprint", {})
    if not is_date(bp.get("version")):
        err("blueprint.version must be an ISO date")
    if not official(bp.get("source", "")):
        err("blueprint.source must be an official URL")
    domains = {d["id"]: d for d in bp.get("domains", [])}
    if sum(d["weight"] for d in domains.values()) != 100:
        err("blueprint domain weights must add up to 100")

    qs = data.get("questions", [])
    seen_ids, seen_stems = set(), {}
    for i, q in enumerate(qs):
        qid = q.get("id", f"#{i}")
        missing, extra = QUESTION_KEYS - q.keys(), q.keys() - QUESTION_KEYS
        if missing:
            err(f"{qid}: missing {sorted(missing)}")
        if extra:
            err(f"{qid}: unknown fields {sorted(extra)}")
        if not re.fullmatch(rf"{re.escape(exam)}-\d{{3}}", qid):
            err(f"{qid}: id must look like {exam}-001")
        if qid in seen_ids:
            err(f"{qid}: duplicate id")
        seen_ids.add(qid)
        if q.get("domain") not in domains:
            err(f"{qid}: unknown domain {q.get('domain')!r}")
        for key in ("scenario", "question"):
            if len(str(q.get(key, "")).strip()) < 20:
                err(f"{qid}: {key} is too short")
        opts, expl = q.get("options"), q.get("explanations")
        if not isinstance(opts, dict) or set(opts) != set(LETTERS) or not all(str(v).strip() for v in opts.values()):
            err(f"{qid}: options must be non-empty A-D")
            continue
        if not isinstance(expl, dict) or set(expl) != set(LETTERS) or not all(len(str(v).strip()) >= 15 for v in expl.values()):
            err(f"{qid}: every option needs an explanation")
        if len({str(v).strip().lower() for v in opts.values()}) != len(opts):
            err(f"{qid}: duplicate options")
        if q.get("answer") not in LETTERS:
            err(f"{qid}: answer must be one of A-D")
        sources = q.get("sources") or []
        if not sources:
            err(f"{qid}: needs at least one source")
        for s in sources:
            if not official(s.get("url", "")):
                err(f"{qid}: source is not official documentation: {s.get('url')}")
            if not s.get("section"):
                err(f"{qid}: source needs a section")
            if urlparse(s.get("url", "")).netloc in MARKDOWN_HOSTS and not s["url"].endswith(".md"):
                err(f"{qid}: link the markdown page, {s['url']}.md")
        if not is_date(q.get("verified_on")):
            err(f"{qid}: verified_on must be an ISO date")
        if q.get("status") not in ("ai-checked", "verified"):
            err(f"{qid}: status must be ai-checked or verified")
        if not isinstance(q.get("volatile"), bool):
            err(f"{qid}: volatile must be true or false")
        stem = re.sub(r"\W+", " ", str(q.get("question", "")) + str(q.get("scenario", ""))).lower().strip()
        if stem in seen_stems:
            err(f"{qid}: same text as {seen_stems[stem]}")
        seen_stems[stem] = qid

    if qs and domains:
        counts = Counter(q.get("domain") for q in qs)
        for did, d in domains.items():
            target = d["weight"] * len(qs) / 100
            if abs(counts[did] - target) > max(1.5, target * 0.35):
                warn(f"domain {did} ({d['name']}): {counts[did]} questions, weight suggests ~{target:.0f}")
        answers = Counter(q.get("answer") for q in qs)
        for letter in LETTERS:
            share = answers[letter] / len(qs)
            if len(qs) >= 12 and not 0.12 <= share <= 0.40:
                warn(f"answer {letter} is correct in {answers[letter]}/{len(qs)} questions")
    return errors, warnings


def alnum(text):
    return re.sub(r"[\W_]+", "", text.casefold())


def missing_sections(text, sections):
    """Sections that are no longer a heading of a markdown page."""
    text = re.sub(r"(?ms)^[ \t]*(```|~~~).*?^[ \t]*\1[^\n]*$", "", text)  # a "# comment" in code is not a heading
    heads = re.findall(r"(?m)^[ \t]*#{1,6}[ \t]+(.+?)[ \t]*$", text)
    # a heading can be a link, and can end in an explicit {#id}
    heads = {alnum(re.sub(r"\[([^\]]*)\]\([^)]*\)|\{#[^}]*\}", r"\1", h)) for h in heads}
    return sorted(s for s in sections if alnum(s) not in heads)


def markdown_url(url):
    """Where the page can be read as markdown, or None when it only exists as HTML."""
    if url.endswith(".md"):
        return url
    return url + ".md" if urlparse(url).netloc == "support.claude.com" else None


def fetch(url):
    """Page text. Retries once, so that one timeout does not fail a weekly run."""
    req = urllib.request.Request(url, headers={"User-Agent": "question-validator"})
    for attempt in (1, 2):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read().decode("utf-8", "replace")
        except OSError as e:  # HTTPError, URLError and timeouts
            if attempt == 2 or getattr(e, "code", None) in (404, 410):
                raise
            time.sleep(5)


def dead_urls(cited):
    """cited: {url: {section: [question ids]}}. Returns unreachable pages and vanished sections."""
    dead = []
    for url in sorted(cited):
        try:
            text, md = fetch(url), markdown_url(url)
            if md:
                text = text if md == url else fetch(md)
                dead += [f"{url} -> no section {s!r} (cited by {', '.join(cited[url][s])})"
                         for s in missing_sections(text, cited[url])]
        except OSError as e:
            dead.append(f"{url} -> {e}")
    return dead


def main(argv):
    check_urls = "--urls" in argv
    files = [a for a in argv if a != "--urls"] or sorted(
        str(p) for p in Path("exams").glob("*/questions.*.json"))
    if not files:
        print("no question files found")
        return 1
    failed, urls = False, {}
    for f in files:
        try:
            data = json.loads(Path(f).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as e:
            print(f"{f}: cannot read: {e}")
            failed = True
            continue
        errors, warnings = check(data, Path(f))
        for q in data.get("questions", []):
            for s in q.get("sources") or []:
                urls.setdefault(s.get("url", ""), {}).setdefault(s.get("section", ""), []).append(q.get("id", "?"))
        print(f"{f}: {len(data.get('questions', []))} questions, {len(errors)} errors, {len(warnings)} warnings")
        for e in errors:
            print(f"  ERROR {e}")
        for w in warnings:
            print(f"  warn  {w}")
        failed |= bool(errors)
    if check_urls:
        dead = dead_urls(urls)
        print(f"source URLs: {len(urls)} checked, {len(dead)} failed")
        for d in dead:
            print(f"  ERROR {d}")
        failed |= bool(dead)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
