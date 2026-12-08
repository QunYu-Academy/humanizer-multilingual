#!/usr/bin/env python3
"""Check the package files of Humanizer Multilingual without external dependencies."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "humanizer-multilingual"
SECTIONS = [
    "## Market and register",
    "## Local conventions",
    "## AI tells",
    "## Translation residue",
    "## Trade boilerplate",
    "## Examples",
    "### Product page",
    "### Blog",
]
errors: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
meta = re.match(r"\A---\n(.*?)\n---\n", skill, re.S)
if not meta:
    sys.exit("SKILL.md must begin with YAML front matter")
meta_text = meta.group(1)
if not re.search(r"(?m)^name: humanizer-multilingual$", meta_text):
    fail("SKILL.md name must be humanizer-multilingual")
version = re.search(r'(?m)^\s+version:\s*"([0-9]+\.[0-9]+\.[0-9]+)"', meta_text)
if not version:
    sys.exit("Add metadata.version to SKILL.md")
version = version.group(1)
description = " ".join(re.search(r"(?m)^description: \|\n((?:  .*\n)+)", meta_text + "\n").group(1).split())

plugin = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
first_heading = re.search(r"(?m)^## ([0-9]+\.[0-9]+\.[0-9]+)$", changelog)
versions = {version, plugin.get("version"), first_heading.group(1) if first_heading else None}
if len(versions) != 1:
    fail(f"Use one version in SKILL.md, plugin.json, and CHANGELOG.md: {sorted(map(str, versions))}")
for d in [plugin.get("description", "")] + [p.get("description", "") for p in market.get("plugins", [])]:
    if not description.startswith(d):
        fail("Plugin descriptions must equal the first sentence of the SKILL.md description")

# Patterns numbered 1..N without gaps, and every § reference points at one.
numbers = [int(n) for n in re.findall(r"(?m)^### ([0-9]+)\. ", skill)]
if numbers != list(range(1, len(numbers) + 1)):
    fail(f"Number SKILL.md patterns from 1 without gaps: {numbers}")
refs = {int(n) for n in re.findall(r"§([0-9]+)", skill)}
bad = sorted(r for r in refs if not 1 <= r <= len(numbers))
if bad:
    fail(f"SKILL.md refers to missing patterns: {bad}")

# Every language in the table has a file with the required sections, and vice versa.
listed = set(re.findall(r"`languages/([a-z]{2})\.md`", skill))
files = {p.stem for p in (SKILL_DIR / "languages").glob("*.md")}
if listed != files:
    fail(f"Language table and files differ: table only {sorted(listed - files)}, files only {sorted(files - listed)}")
for code in sorted(files):
    text = (SKILL_DIR / "languages" / f"{code}.md").read_text(encoding="utf-8")
    missing = [s for s in SECTIONS if s not in text]
    if missing:
        fail(f"languages/{code}.md is missing {missing}")

for ref in re.findall(r"`(references/[a-z0-9-]+\.md)`", skill):
    if not (SKILL_DIR / ref).exists():
        fail(f"SKILL.md points at missing {ref}")

# README pattern table and language count stay in sync with SKILL.md.
readme = (ROOT / "README.md").read_text(encoding="utf-8")
readme_numbers = sorted({int(n) for n in re.findall(r"(?m)^\| ([0-9]+) \|", readme)})
if readme_numbers != list(range(1, len(numbers) + 1)):
    fail(f"README must list patterns 1 to {len(numbers)}: {readme_numbers}")
if f"{len(files)} 种语言" not in readme:
    fail(f"README should say {len(files)} 种语言")
if "github.com/blader/humanizer" not in readme:
    fail("README must credit blader/humanizer")

# Test cases cover every language.
cases = json.loads((ROOT / "tests" / "cases.json").read_text(encoding="utf-8"))
ids = [c["id"] for c in cases]
if len(ids) != len(set(ids)):
    fail("Test case ids must be unique")
uncovered = files - {c["language"] for c in cases}
if uncovered:
    fail(f"No test case for {sorted(uncovered)}")

words = len(skill.split())
if words > 6000:
    fail(f"Keep SKILL.md at 6,000 words or fewer; it has {words}")

if errors:
    print("\n".join(f"- {e}" for e in errors))
    sys.exit(1)
print(f"humanizer-multilingual v{version}: {len(numbers)} patterns, {len(files)} languages, {len(cases)} test cases, SKILL.md {words} words. OK")
