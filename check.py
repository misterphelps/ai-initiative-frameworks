#!/usr/bin/env python3
"""Content checks for the AI initiative frameworks repo.

Usage: python check.py [FILE ...]
No arguments checks every published file. Prints OK and exits 0, or one line
per failure and exits 1. Standard library only.
"""
import re
import sys
from pathlib import Path

SIMPLER = ["Safe and internal", "Iteratable and expandable", "Measurable in minutes or dollars",
           "Practical workflow value", "Low friction", "Existing tools and data", "Real C-suite visibility"]
EXPAND = ["Evidence-based", "Cross-functional", "Precedent-setting", "Aligned to the roadmap",
          "Non-redundant", "Dependency-aware"]
PUBLISHED = ["SIMPLER.md", "EXPAND.md", "SKILL.md", "README.md", "CONTRIBUTING.md", "CHANGELOG.md",
             "web/simpler.md", "web/expand.md", "web/llms.txt"]

HEADINGS = {
    "SIMPLER.md": SIMPLER, "web/simpler.md": SIMPLER,
    "EXPAND.md": EXPAND, "web/expand.md": EXPAND,
}
VERSIONED = {"SIMPLER.md", "EXPAND.md"}
VERSION_RE = re.compile(r"^Version \d+\.\d+ \(\d{4}-\d{2}-\d{2}\)$")
ZERO_WIDTH = re.compile("[​-‍﻿]")
ROOT = Path(__file__).resolve().parent


def key(arg):
    """Normalize a path argument to a repo-relative posix key."""
    p = Path(arg)
    if p.is_absolute():
        try:
            return p.resolve().relative_to(ROOT).as_posix()
        except ValueError:
            return p.as_posix()
    return p.as_posix().lstrip("./") if p.as_posix().startswith("./") else p.as_posix()


def check_file(name):
    errors = []
    path = ROOT / name
    if not path.is_file():
        return [f"{name}: missing file"]
    text = path.read_text(encoding="utf-8")
    if "<!--" in text:
        errors.append(f"{name}: contains HTML comment '<!--'")
    if ZERO_WIDTH.search(text):
        errors.append(f"{name}: contains zero-width character")
    if name.endswith(".md"):
        for credit in ("Paul Phelps", "Productivity Engines"):
            if credit not in text:
                errors.append(f"{name}: missing credit '{credit}'")
    if name in HEADINGS:
        found = [ln[4:].strip() for ln in text.splitlines() if ln.startswith("### ")]
        pos = 0
        for want in HEADINGS[name]:
            try:
                pos = found.index(want, pos) + 1
            except ValueError:
                errors.append(f"{name}: missing or out-of-order '### {want}' heading")
    if name in VERSIONED:
        if not any(VERSION_RE.match(ln) for ln in text.splitlines()):
            errors.append(f"{name}: missing 'Version X.Y (YYYY-MM-DD)' line")
    return errors


def main(argv):
    files = [key(a) for a in argv] or PUBLISHED
    errors = []
    for name in files:
        errors.extend(check_file(name))
    if errors:
        print("\n".join(errors))
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
