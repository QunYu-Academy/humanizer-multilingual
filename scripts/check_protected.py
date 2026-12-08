#!/usr/bin/env python3
"""Check that an edited Markdown or HTML file kept every protected part of the source.

Usage: python3 scripts/check_protected.py SOURCE EDITED

Markdown: YAML front matter, fenced and inline code, headings, link and image
targets, table rows, shortcodes, and explicit ids must be identical.
HTML: the tag structure with every attribute except `alt`, comments (including
WordPress block comments), <script>/<style> content, <head> text such as the
title, and table cell text must be identical. Visible text and `alt` may change.

Returns 0 when everything protected is unchanged, 1 otherwise. Read only.
The Markdown checks follow tests/check_structure.py in op7418/Humanizer-zh (MIT).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path


def markdown_parts(text: str) -> dict[str, object]:
    front = re.match(r"\A---\n.*?\n---\n", text, re.S)
    return {
        "front_matter": front.group(0) if front else None,
        "fenced_code": re.findall(r"^```[^\n]*\n.*?^```[ \t]*$", text, re.M | re.S),
        "inline_code": re.findall(r"(?<!`)`([^`\n]+)`(?!`)", text),
        "headings": re.findall(r"^#{1,6} .+$", text, re.M),
        "link_targets": re.findall(r"\]\(([^\n)]+)\)", text),
        "table_rows": re.findall(r"^\|.*\|$", text, re.M),
        "shortcodes": re.findall(r"\[[a-z0-9_-]+(?: [^\]\n]*)?\]", text),
        "explicit_ids": re.findall(r'<[^>]+\bid="[^"]+"[^>]*>', text),
    }


class HtmlParts(HTMLParser):
    RAW = {"script", "style"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.tags: list[str] = []
        self.comments: list[str] = []
        self.raw: list[str] = []
        self.head_text: list[str] = []
        self.cells: list[str] = []
        self.stack: list[str] = []

    def handle_starttag(self, tag, attrs):
        kept = sorted((k, v or "") for k, v in attrs if k != "alt")
        self.tags.append(f"<{tag} {kept}>")
        if tag not in {"img", "meta", "link", "br", "hr", "input", "source"}:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        kept = sorted((k, v or "") for k, v in attrs if k != "alt")
        self.tags.append(f"<{tag} {kept}/>")

    def handle_endtag(self, tag):
        self.tags.append(f"</{tag}>")
        if tag in self.stack:
            while self.stack and self.stack.pop() != tag:
                pass

    def handle_comment(self, data):
        self.comments.append(data.strip())

    def handle_data(self, data):
        if not data.strip():
            return
        if self.stack and self.stack[-1] in self.RAW:
            self.raw.append(data.strip())
        elif "head" in self.stack:
            self.head_text.append(data.strip())
        elif any(t in self.stack for t in ("td", "th")):
            self.cells.append(" ".join(data.split()))


def html_parts(text: str) -> dict[str, object]:
    parser = HtmlParts()
    parser.feed(text)
    return {
        "tags_and_attributes": parser.tags,
        "comments": parser.comments,
        "script_and_style": parser.raw,
        "head_text": parser.head_text,
        "table_cells": parser.cells,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source", type=Path)
    ap.add_argument("edited", type=Path)
    args = ap.parse_args()
    is_html = args.source.suffix.lower() in {".html", ".htm"}
    extract = html_parts if is_html else markdown_parts
    before = extract(args.source.read_text(encoding="utf-8"))
    after = extract(args.edited.read_text(encoding="utf-8"))
    checks = {key: before[key] == after[key] for key in before}
    report = {"mode": "html" if is_html else "markdown", "preserved": checks, "passed": all(checks.values())}
    for key, ok in checks.items():
        if not ok:
            a, b = before[key], after[key]
            if isinstance(a, list) and isinstance(b, list):
                diff = [(x, y) for x, y in zip(a, b) if x != y][:3]
                report.setdefault("first_differences", {})[key] = diff or f"count {len(a)} -> {len(b)}"
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
