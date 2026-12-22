#!/usr/bin/env python3
"""Check that the generated study artifacts are complete and match their sources.

For every guide_<lang>.md:
  - markdown: no '---' rule directly followed by text (pandoc then misreads the
    rest of the chapter as a YAML block or a table);
  - pdf/guide_<lang>.pdf opens, has every H1-H3 heading of the guide and keeps the
    guide's non-Latin letters (missing glyphs drop out of the text layer);
  - epub/guide_<lang>.epub is a valid EPUB container, every XHTML file parses,
    dc:language matches the guide, right-to-left guides are marked rtl, every
    heading is present and no raw ``` fence leaked into the text.
For every exams/ccar-f/practical/questions.<lang>.json: anki/practical_test_<lang>.apkg
holds one note per question. README.md and exams/**/*.md: every relative link points to an
existing file and, for Markdown targets, an existing anchor.

Usage: python3 utils/check_artifacts.py [--root DIR] [--only pdf,epub,anki,readme,markdown]
Needs PyMuPDF for the PDF checks (pip install pymupdf).
"""
import argparse
import functools
import json
import re
import sqlite3
import sys
import tempfile
import unicodedata
import zipfile
from pathlib import Path
from urllib.parse import unquote
from xml.etree import ElementTree

RTL = {"ar", "he", "ur"}
# Arabic-script text extraction splits the lam-alef ligature and reorders it,
# so alef forms are dropped before comparing.
ARABIC_FOLD = str.maketrans({c: None for c in "اأإآٱـ"} | {"ى": "ي"})
NS = {
    "c": "urn:oasis:names:tc:opendocument:xmlns:container",
    "opf": "http://www.idpf.org/2007/opf",
    "dc": "http://purl.org/dc/elements/1.1/",
}


def lang_tag(lang):
    head, _, tail = lang.partition("-")
    return f"{head}-{tail.upper()}" if tail else head


def strip_marks(s):
    s = unicodedata.normalize("NFKC", s)
    return "".join(c for c in s if not unicodedata.combining(c))


def squash(s):
    """Letters and digits only, for comparing left-to-right text."""
    return re.sub(r"[\W_]+", "", strip_marks(s)).lower()


def rtl_fold(s):
    return strip_marks(s).translate(ARABIC_FOLD).lower()


def word_keys(s):
    """Order-free word keys, for text extracted from right-to-left PDFs."""
    return {"".join(sorted(w)) for w in re.findall(r"\w+", rtl_fold(s))}


def rtl_heading_found(heading, keys, folded):
    """Right-to-left PDF text layers glue table cells together, split words with
    spaces and drop the odd letter of a ligature, although the page renders
    correctly. A heading counts as present when at most one of its words, and
    at most a third of them, cannot be found as a word or inside the text."""
    words = re.findall(r"\w+", rtl_fold(heading))
    missing = [w for w in words if "".join(sorted(w)) not in keys and w not in folded]
    return len(missing) <= min(1, len(words) // 3)


def markdown_lines(path):
    """Yield (line_no, line, in_fence) for a markdown file."""
    fence = False
    for no, line in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
        if line.startswith("```"):
            fence = not fence
            yield no, line, True
            continue
        yield no, line, fence


def headings(path):
    out = []
    for _, line, fence in markdown_lines(path):
        m = None if fence else re.match(r"#{1,3}\s+(.*)", line)
        if m:
            text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", m.group(1))
            text = re.sub(r"[`*]", "", text).replace("\\", "").strip()
            if squash(text):
                out.append(text)
    return out


def non_latin_letters(text):
    return sum(1 for c in text if c.isalpha() and ord(c) > 0x24F)


class Report:
    def __init__(self):
        self.errors = []
        self.checked = 0

    def fail(self, what, msg):
        self.errors.append(f"{what}: {msg}")

    def missing_headings(self, what, missing, total):
        if missing:
            shown = "; ".join(repr(h) for h in missing[:3])
            self.fail(what, f"{len(missing)} of {total} headings missing, e.g. {shown}")


def check_markdown(root, guides, rep):
    for md in guides:
        prev = None
        for no, line, fence in markdown_lines(md):
            if not fence and prev == "---" and line != "":
                rep.fail(md.name, f"line {no - 1}: '---' must be followed by a blank line")
            prev = None if fence else line
        rep.checked += 1


def check_pdfs(root, guides, rep):
    import pymupdf  # imported here so the other checks run without it

    for md in guides:
        lang = md.stem[len("guide_"):]
        pdf = root / "pdf" / f"guide_{lang}.pdf"
        what = pdf.relative_to(root).as_posix()
        if not pdf.exists():
            rep.fail(what, "missing")
            continue
        try:
            doc = pymupdf.open(pdf)
            text = " ".join(page.get_text() for page in doc)
        except Exception as e:
            rep.fail(what, f"cannot open: {e}")
            continue
        rep.checked += 1
        if doc.page_count < 10:
            rep.fail(what, f"only {doc.page_count} pages")
        heads = headings(md)
        if lang in RTL:
            keys, folded = word_keys(text), re.sub(r"\s+", "", rtl_fold(text))
            missing = [h for h in heads if not rtl_heading_found(h, keys, folded)]
        else:
            flat = squash(text)
            missing = [h for h in heads if squash(h) not in flat]
        rep.missing_headings(what, missing, len(heads))
        source = non_latin_letters(md.read_text(encoding="utf-8"))
        if source > 1000 and non_latin_letters(text) < 0.9 * source:
            rep.fail(what, f"only {non_latin_letters(text)} of {source} non-Latin letters survived (missing font?)")
        if lang == "hi":
            fonts = {f[3] for page in doc for f in page.get_fonts()}
            if not any("Devanagari" in f for f in fonts):
                rep.fail(what, "no Devanagari font embedded")


def check_epubs(root, guides, rep):
    for md in guides:
        lang = md.stem[len("guide_"):]
        epub = root / "epub" / f"guide_{lang}.epub"
        what = epub.relative_to(root).as_posix()
        if not epub.exists():
            rep.fail(what, "missing")
            continue
        try:
            z = zipfile.ZipFile(epub)
        except zipfile.BadZipFile as e:
            rep.fail(what, f"not a zip: {e}")
            continue
        rep.checked += 1
        first = z.infolist()[0]
        if first.filename != "mimetype" or z.read("mimetype") != b"application/epub+zip" \
                or first.compress_type != zipfile.ZIP_STORED:
            rep.fail(what, "first entry must be an uncompressed 'mimetype' file")
        try:
            container = ElementTree.fromstring(z.read("META-INF/container.xml"))
            opf_path = container.find(".//c:rootfile", NS).get("full-path")
            opf = ElementTree.fromstring(z.read(opf_path))
        except (KeyError, AttributeError, ElementTree.ParseError) as e:
            rep.fail(what, f"broken container or package document: {e}")
            continue
        base = opf_path.rsplit("/", 1)[0] + "/" if "/" in opf_path else ""
        names = set(z.namelist())
        items = [unquote(i.get("href")) for i in opf.findall(".//opf:manifest/opf:item", NS)]
        absent = [h for h in items if base + h not in names]
        if absent:
            rep.fail(what, f"manifest lists files that are not in the book: {absent[:3]}")
        language = opf.findtext(".//dc:language", default="", namespaces=NS)
        if language != lang_tag(lang):
            rep.fail(what, f"dc:language is {language!r}, expected {lang_tag(lang)!r}")
        spine = opf.find(".//opf:spine", NS)
        if lang in RTL and (spine is None or spine.get("page-progression-direction") != "rtl"):
            rep.fail(what, "right-to-left book without page-progression-direction='rtl'")

        texts = []
        for name in sorted(n for n in names if n.endswith((".xhtml", ".html"))):
            raw = z.read(name)
            try:
                tree = ElementTree.fromstring(raw)
            except ElementTree.ParseError as e:
                rep.fail(what, f"{name} is not well-formed XML: {e}")
                continue
            if lang in RTL and name.endswith(".xhtml") and "/text/" in name and tree.get("dir") != "rtl":
                rep.fail(what, f"{name} is not marked dir='rtl'")
                break
            texts.append(" ".join(tree.itertext()))
        text = " ".join(texts)
        if "```" in text:
            rep.fail(what, "raw ``` fence in the text: a code block was not parsed")
        flat = squash(text)
        heads = headings(md)
        rep.missing_headings(what, [h for h in heads if squash(h) not in flat], len(heads))


def check_anki(root, rep):
    for bank in sorted(root.glob("exams/ccar-f/practical/questions.*.json")):
        lang = bank.name[len("questions."):-len(".json")]
        apkg = root / "anki" / f"practical_test_{lang}.apkg"
        what = apkg.relative_to(root).as_posix()
        try:
            expected = len(json.loads(bank.read_text(encoding="utf-8"))["questions"])
        except (ValueError, KeyError) as e:
            rep.fail(bank.name, f"unreadable: {e}")
            continue
        if not apkg.exists():
            rep.fail(what, "missing")
            continue
        rep.checked += 1
        try:
            with zipfile.ZipFile(apkg) as z, tempfile.TemporaryDirectory() as tmp:
                db = next((n for n in ("collection.anki21", "collection.anki2") if n in z.namelist()), None)
                if not db:
                    rep.fail(what, "no collection database inside")
                    continue
                z.extract(db, tmp)
                con = sqlite3.connect(Path(tmp) / db)
                notes = con.execute("select count(*) from notes").fetchone()[0]
                con.close()
        except (zipfile.BadZipFile, sqlite3.Error) as e:
            rep.fail(what, f"unreadable: {e}")
            continue
        if notes != expected:
            rep.fail(what, f"{notes} notes, but {bank.name} has {expected} questions")


@functools.lru_cache(maxsize=None)
def anchors(path):
    """Fragment ids a Markdown file defines: explicit id="..." and GitHub heading slugs."""
    text = path.read_text(encoding="utf-8")
    ids = set(re.findall(r'id="([^"]+)"', text))
    for _, line, in_fence in markdown_lines(path):
        m = not in_fence and re.match(r"#{1,6}\s+(.*)", line)
        if m:
            slug = re.sub(r"[^\w\- ]", "", strip_marks(m.group(1)).lower()).replace(" ", "-")
            ids.add(slug)
    return ids


def check_readme(root, rep):
    """Relative links in README.md, CONTRIBUTING.md and the exam pages point to existing files and anchors."""
    pages = [root / "README.md", root / "CONTRIBUTING.md", *sorted((root / "exams").rglob("*.md"))]
    for page in pages:
        if not page.exists():
            continue
        rep.checked += 1
        name = str(page.relative_to(root))
        for target in re.findall(r"\]\(\s*<?([^)\s>]+)>?\s*\)", page.read_text(encoding="utf-8")):
            if re.match(r"[a-z]+:", target):
                continue
            path, _, frag = unquote(target).partition("#")
            dest = (page.parent / path).resolve() if path else page
            if not dest.exists():
                rep.fail(name, f"link to missing file {target}")
            elif frag and dest.suffix == ".md" and frag not in anchors(dest):
                rep.fail(name, f"link to missing anchor {target}")


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=".", type=Path)
    ap.add_argument("--only", default="markdown,pdf,epub,anki,readme")
    args = ap.parse_args(argv)
    root, only = args.root.resolve(), set(args.only.split(","))
    guides = sorted(root.glob("guide_*.md"))
    if not guides:
        print("no guide_*.md files found")
        return 1

    rep = Report()
    if "markdown" in only:
        check_markdown(root, guides, rep)
    if "pdf" in only:
        check_pdfs(root, guides, rep)
    if "epub" in only:
        check_epubs(root, guides, rep)
    if "anki" in only:
        check_anki(root, rep)
    if "readme" in only:
        check_readme(root, rep)

    print(f"{rep.checked} artifacts checked, {len(rep.errors)} problems")
    for e in rep.errors:
        print(f"  ERROR {e}")
    return 1 if rep.errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
