#!/usr/bin/env python3
"""Validate questions/<code>.<lang>.json against questions/schema.json rules (stdlib only).

Usage: python3 utils/validate_questions.py questions/ccdv-f.en.json [--urls]
--urls also GETs every source URL and requires HTTP 200 (needs network).
"""
import json, re, sys, urllib.request
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

HOSTS = ("platform.claude.com", "docs.claude.com", "code.claude.com", "support.claude.com",
         "claude.com", "anthropic.com", "modelcontextprotocol.io", "anthropic.skilljar.com")
GH_PREFIXES = ("/anthropics/", "/modelcontextprotocol/")
LETTERS = ["A", "B", "C", "D"]


def host_ok(url):
    u = urlparse(url)
    if u.scheme != "https":
        return False
    if u.netloc == "github.com":
        return u.path.startswith(GH_PREFIXES)
    return any(u.netloc == h or u.netloc.endswith("." + h) for h in HOSTS)


def check_type(errs, where, val, typ, key):
    if not isinstance(val, typ) or (typ is int and isinstance(val, bool)):
        errs.append(f"{where}.{key}: expected {typ.__name__}")
        return False
    return True


def validate(doc, check_urls=False):
    errs = []
    schema = json.loads((Path(__file__).parent.parent / "questions" / "schema.json").read_text())
    top = schema["properties"]
    for k in schema["required"]:
        if k not in doc:
            errs.append(f"missing top-level key {k}")
    for k in doc:
        if k not in top:
            errs.append(f"unknown top-level key {k}")
    if doc.get("exam") not in top["exam"]["enum"]:
        errs.append("exam: not an allowed code")
    if doc.get("status") not in top["status"]["enum"]:
        errs.append("status: not allowed")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(doc.get("verified_on", ""))):
        errs.append("verified_on: expected YYYY-MM-DD")
    qs = doc.get("questions")
    if not isinstance(qs, list) or not qs:
        return errs + ["questions: expected a non-empty list"]

    qdef = schema["$defs"]["question"]["properties"]
    min_len = {k: v.get("minLength", 0) for k, v in qdef.items()}
    ids = set()
    for i, q in enumerate(qs):
        w = q.get("id", f"#{i}")
        for k in schema["$defs"]["question"]["required"]:
            if k not in q:
                errs.append(f"{w}: missing {k}")
        for k in q:
            if k not in qdef:
                errs.append(f"{w}: unknown key {k}")
        if w in ids:
            errs.append(f"{w}: duplicate id")
        ids.add(w)
        if not re.fullmatch(qdef["id"]["pattern"], str(w)):
            errs.append(f"{w}: id must look like ccdv-f-d2-01")
        for k in ("domain_name", "task_statement", "scenario", "question"):
            v = q.get(k)
            if not isinstance(v, str) or len(v) < min_len[k]:
                errs.append(f"{w}.{k}: string of at least {min_len[k]} chars required")
        if not isinstance(q.get("domain"), int) or isinstance(q.get("domain"), bool):
            errs.append(f"{w}.domain: expected integer")
        elif q["id"].split("-d")[-1].split("-")[0] != str(q["domain"]):
            errs.append(f"{w}: id domain does not match domain {q['domain']}")
        if not isinstance(q.get("volatile"), bool):
            errs.append(f"{w}.volatile: expected boolean")
        opts = q.get("options")
        if not isinstance(opts, list) or [o.get("letter") for o in opts if isinstance(o, dict)] != LETTERS:
            errs.append(f"{w}.options: need exactly 4 options lettered A,B,C,D in order")
        else:
            for o in opts:
                if set(o) != {"letter", "text", "explanation"}:
                    errs.append(f"{w}.{o['letter']}: keys must be letter,text,explanation")
                elif len(str(o["text"])) < 3 or len(str(o["explanation"])) < 20:
                    errs.append(f"{w}.{o['letter']}: text/explanation too short (every option needs an explanation)")
            if len({o["text"] for o in opts}) < 4:
                errs.append(f"{w}: duplicate option text")
        if q.get("answer") not in LETTERS:
            errs.append(f"{w}.answer: must be A-D")
        srcs = q.get("sources")
        if not isinstance(srcs, list) or not srcs:
            errs.append(f"{w}.sources: at least one required")
        else:
            for s in srcs:
                if not isinstance(s, dict) or set(s) != {"url", "section"} or not s["section"]:
                    errs.append(f"{w}.sources: each needs url and non-empty section")
                elif not host_ok(s["url"]):
                    errs.append(f"{w}: source host not allowed: {s['url']}")
                elif check_urls:
                    try:
                        code = urllib.request.urlopen(urllib.request.Request(
                            s["url"], headers={"User-Agent": "Mozilla/5.0"}), timeout=20).status
                    except Exception as e:  # noqa: BLE001
                        code = getattr(e, "code", repr(e))
                    if code != 200:
                        errs.append(f"{w}: {s['url']} returned {code}")
    dist = Counter(q.get("answer") for q in qs)
    if len(qs) >= 8 and max(dist.values()) > len(qs) * 0.4:
        errs.append(f"answer letters not spread evenly: {dict(sorted(dist.items()))}")
    return errs


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    bad = 0
    for p in args:
        errs = validate(json.loads(Path(p).read_text()), "--urls" in sys.argv)
        print(f"{p}: {'OK' if not errs else str(len(errs)) + ' error(s)'}")
        for e in errs:
            print("  -", e)
        bad += bool(errs)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
