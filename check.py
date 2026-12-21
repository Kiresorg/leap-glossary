#!/usr/bin/env python3
"""Check the built site before it is published.

Usage:  python3 build.py && python3 check.py

It confirms that:
  1. every entry in glossary.md was read and is in site/glossary.json
  2. every link between terms points to a real entry
  3. no name that must stay out appears in any file of this project
  4. the page loads nothing from other websites
"""

import hashlib
import json
import re
import sys
from pathlib import Path

import build

ROOT = Path(__file__).resolve().parent

# The names that must stay out are stored as SHA-256 codes, so that this file
# does not contain them either. Each is one word, or two words with one space,
# in lowercase. To get the code for another name:
#   python3 -c "import hashlib; print(hashlib.sha256(b'the name').hexdigest())"
KEEP_OUT = {
    "f611beab46437c769c2c4a665d0ab8fbe29827c1ec42cb173838b66863e0771c",
    "4f8ac1d4ff1856a513ab93fcce8f8d65a310aa130993190139cb8c6cb6fa4a58",
    "a47df1df19657c2da51c5b0aaddc7dfb696fdbbb73b918a5800d48720efaade2",
    "aa82de93b6ec718db2413478a5283242272b1132b76f92519e63774eaf97930c",
}
# Ordinary design terms that contain one of those words. They are allowed.
ALLOWED = ("low-fidelity", "high-fidelity")
SKIP_FOLDERS = {".git", "vendor", "__pycache__"}


def check_entries(entries, source):
    # Counted separately from build.py, so that a mistake there shows up here.
    written = sum(line.startswith("**") for line in source.splitlines())
    if written != len(entries):
        yield f"glossary.md has {written} entries but the site has {len(entries)}."
    if entries != build.build(source):
        yield "site/glossary.json is out of date. Run build.py again."
    for entry in entries:
        if not entry["definition"]:
            yield f"'{entry['term']}' has no definition."


def check_links(entries):
    ids = [entry["id"] for entry in entries]
    if len(ids) != len(set(ids)):
        yield "two entries have the same web address."
    for entry in entries:
        pieces = entry["definition"] + entry.get("example", []) + entry.get("note", [])
        targets = [p["to"] for p in pieces if isinstance(p, dict) and "to" in p]
        for target in targets + entry.get("sameWord", []):
            if target not in ids:
                yield f"'{entry['term']}' links to '{target}', which does not exist."


def check_names():
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or SKIP_FOLDERS & set(path.relative_to(ROOT).parts):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for number, line in enumerate((path.name + "\n" + text).splitlines()):
            line = line.lower()
            for phrase in ALLOWED:
                line = line.replace(phrase, "")
            words = re.findall(r"[a-z]+", line)
            for name in words + [" ".join(pair) for pair in zip(words, words[1:])]:
                if hashlib.sha256(name.encode()).hexdigest() in KEEP_OUT:
                    yield f"{path.relative_to(ROOT)}, line {number}: contains '{name}', which must stay out."


def check_outside_loads():
    for name in ("index.html", "style.css", "app.js"):
        text = (ROOT / "site" / name).read_text(encoding="utf-8")
        for address in re.findall(r"""(?:https?:)?//[a-z0-9.-]+\.[a-z]{2,}[^\s"')]*""", text):
            yield f"site/{name} uses another website: {address}"


def main():
    source = build.SOURCE.read_text(encoding="utf-8")
    entries = json.loads(build.TARGET.read_text(encoding="utf-8"))
    checks = [
        ("Every entry was read", check_entries(entries, source)),
        ("Every link points to a real entry", check_links(entries)),
        ("No name that must stay out", check_names()),
        ("Nothing loaded from other websites", check_outside_loads()),
    ]
    failed = False
    for title, problems in checks:
        problems = list(problems)
        failed = failed or bool(problems)
        print(f"{'FAILED' if problems else 'ok    '}  {title}")
        for problem in problems:
            print(f"          {problem}")
    sys.exit("The site is not ready to publish." if failed else 0)


if __name__ == "__main__":
    main()
