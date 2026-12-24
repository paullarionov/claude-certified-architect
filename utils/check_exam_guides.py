#!/usr/bin/env python3
"""Find official exam guides that the exam pages do not link yet.

Reads the certification FAQ on the Claude Partner Network portal, which links the
current exam guide PDF of every exam, keeps the English guides and prints each one
that no exams/*/README.md links. A new version of a guide gets a new address, so
this is how a new version shows up.

Usage: python3 utils/check_exam_guides.py [--root DIR]
Exit code: 0 when every guide is linked, 1 when there is a new one, 2 when the
FAQ page could not be read or links no guide at all.
"""
import argparse
import re
import sys
import urllib.request
from pathlib import Path
from urllib.parse import unquote

FAQ = "https://anthropic-partners.skilljar.com/page/faq-certifications"
PDF = re.compile(r"https://cc\.sj-cdn\.net/[^\"' )<>]+?\.pdf", re.I)


def guide_links(text):
    """English exam guide PDFs, decoded, in page order."""
    out = []
    for url in PDF.findall(text):
        name = unquote(url).replace("+", " ").replace("_", " ").lower()
        if "exam guide" in name and "japanese" not in name and url not in out:
            out.append(url)
    return out


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=".", type=Path)
    args = ap.parse_args(argv)
    try:
        req = urllib.request.Request(FAQ, headers={"User-Agent": "Mozilla/5.0 (exam-guide-check)"})
        page = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    except OSError as e:
        print(f"could not read {FAQ}: {e}")
        return 2
    official = guide_links(page)
    if not official:
        print(f"{FAQ} links no exam guide: the page layout may have changed")
        return 2
    linked = set()
    for readme in sorted((args.root / "exams").glob("*/README.md")):
        linked |= {unquote(u) for u in PDF.findall(readme.read_text(encoding="utf-8"))}
    new = [u for u in official if unquote(u) not in linked]
    print(f"{len(official)} official exam guides, {len(new)} not linked from exams/*/README.md")
    for u in new:
        print(f"  NEW {unquote(u)}")
    return 1 if new else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
