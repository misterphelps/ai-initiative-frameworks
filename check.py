#!/usr/bin/env python3
"""Content checks for the AI initiative frameworks repo.

Usage: python check.py [--release] [FILE ...]
No arguments checks every published file. Prints OK and exits 0, or one line
per failure and exits 1. With --release, any published file that still carries
a planned-URL marker also fails. Standard library only.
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
ZERO_WIDTH = re.compile("[\u200b-\u200d\ufeff]")
PLANNED_MARKERS = ("PLANNED URL", "(planned location)", "(the planned home of this repository)")
ROOT = Path(__file__).resolve().parent


def key(arg):
    """Normalize a path argument to a repo-relative posix key.

    Relative paths resolve against the current folder, then must sit under
    ROOT. Anything else keeps its posix form and gets only the generic checks.
    """
    p = Path(arg)
    try:
        return (Path.cwd() / p).resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return p.as_posix()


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


def check_release(name, root=None):
    path = (root or ROOT) / name
    if not path.is_file():
        return []
    errors = []
    for n, ln in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        for marker in PLANNED_MARKERS:
            if marker in ln:
                errors.append(f"{name}:{n}: release blocked, still contains '{marker}'")
    return errors


def main(argv):
    release = "--release" in argv
    files = [key(a) for a in argv if a != "--release"] or PUBLISHED
    errors = []
    for name in files:
        errors.extend(check_file(name))
        if release:
            errors.extend(check_release(name))
    if errors:
        print("\n".join(errors))
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
