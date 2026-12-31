#!/usr/bin/env python3
"""Turn glossary.md into site/glossary.json.

Usage:  python3 build.py

Uses only the Python standard library. If an entry is malformed, the build
stops, names the line and says what is wrong. Nothing is written in that case.

The shape of an entry in glossary.md:

    **term:** the definition, on one line.
    *Example:* an example, on one line.
    *Other meaning:* a short note, on one line.

The example and the note are optional. Entries are separated by a blank line
and sit under a letter heading such as "## B". Everything above the first
letter heading is ignored.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "glossary.md"
TARGET = ROOT / "site" / "glossary.json"

# A review marker used while editing. It is never published.
REVIEW_MARKER = "\u2691"

# Entries whose name is also an everyday word. They are not linked
# automatically, because the link would often point to the wrong meaning.
# To link one on purpose, put it in *italics* in the definition.
NO_AUTO_LINK = {
    "ask", "behavior", "budget", "build", "call", "development", "exchange",
    "field", "fill", "holding", "list", "method", "path", "position", "record",
    "role", "secret", "state", "value",
}

# Phrases in which a glossary word has its everyday meaning. No links here.
PLAIN_PHRASES = [
    "in order", "fixed order", "time order", "what order", "the order they",
    "Order is guaranteed", "Amazon Web Services account", "taken in an account",
    "an account has spent", "watches an account", "user accounts",
    "root user is the account", "trade with each other", "named container",
    "package that holds", "packages that hold", "saved package",
    "packages the result", "owner's permission", "Exchange Commission",
    "written script", "Interface segregation", "Dependency inversion",
    "shares them", "shares documents", "share the", "and share", "to share its",
    "the share that", "rows that share", "question or instructions",
]

# Entries with a meaning in parentheses, such as "bucket (storage)", are not
# linked automatically either. These are the exceptions: in this glossary, the
# word on its own always has this meaning. Form: "word": "full entry name".
AUTO_LINK_AS = {
    "access key": "access key (AWS)",
    "bucket": "bucket (storage)",
    "consumer": "consumer (messaging)",
    "container image": "image (container)",
    "end-to-end test": "end-to-end test (e2e)",
    "holdings": "holding",
    "file path": "path",
    "stock exchange": "exchange",
    "status code": "status code (HTTP)",
    "topic": "topic (messaging)",
    "web request": "request (HTTP)",
}


class GlossaryError(Exception):
    """A problem in glossary.md that the person editing it can fix."""


def slugify(term):
    """'branch (version control)' -> 'branch-version-control'"""
    text = term.lower().replace("&", " and ").replace("'", "").replace("\u2019", "")
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")


def split_term(term):
    """'branch (version control)' -> ('branch', 'version control')"""
    match = re.match(r"^(.*?)\s*\((.+?)\)\s*(.*)$", term)
    if not match:
        return term, None
    return " ".join(p for p in (match[1], match[3]) if p), match[2]


def same_thing(base, extra):
    """True if the words in parentheses are another name for the term, as in
    'UI (user interface)'. False if they only say which meaning is defined,
    as in 'branch (version control)'."""
    a, b = base.lower(), extra.lower()
    if a in b or b in a:
        return True
    for short, long in ((base, extra), (extra, base)):
        letters = re.sub(r"[^A-Za-z]", "", short)
        if len(re.findall(r"[A-Z]", short)) >= 1 and " " not in short and len(long) > len(short):
            initials = iter(re.sub(r"[^a-z]", "", long.lower()))
            if long[0].lower() == short[0].lower() and all(c in initials for c in letters.lower()):
                return True
    return False


# ---------- reading ----------

def parse(text):
    entries, letter, current = [], None, None
    for number, raw in enumerate(text.splitlines(), 1):
        line = raw.replace(REVIEW_MARKER, "").strip()
        line = re.sub(r"  +", " ", line)
        heading = re.match(r"^##\s+(\S+)$", line)
        if heading:
            letter, current = heading[1], None
            continue
        if letter is None:
            continue
        if not line:
            current = None
            continue
        if line.startswith("**"):
            match = re.match(r"^\*\*([^*]+):\*\*\s+(\S.*)$", line)
            if not match:
                raise GlossaryError(
                    f"line {number}: an entry must look like '**term:** definition'. "
                    f"Found: {line[:70]}")
            if current:
                raise GlossaryError(
                    f"line {number}: '{match[1]}' needs a blank line above it.")
            current = {"term": match[1].strip(), "letter": letter, "line": number,
                       "definition": match[2].strip()}
            entries.append(current)
            continue
        label = re.match(r"^\*(Example|Other meaning):\*\s+(\S.*)$", line)
        if label and current:
            key = "example" if label[1] == "Example" else "note"
            if key in current:
                raise GlossaryError(f"line {number}: '{current['term']}' has two '{label[1]}' lines.")
            current[key] = label[2].strip()
            continue
        where = f"in the entry '{current['term']}'" if current else "outside any entry"
        raise GlossaryError(
            f"line {number}: unexpected text {where}. Each part of an entry goes on "
            f"one line. Found: {line[:70]}")
    if not entries:
        raise GlossaryError("no entries found. Is there a letter heading such as '## A'?")
    return entries


def add_ids(entries):
    seen = {}
    for entry in entries:
        entry["id"] = slugify(entry["term"])
        if not entry["id"]:
            raise GlossaryError(f"line {entry['line']}: '{entry['term']}' has no letters or digits.")
        if entry["id"] in seen:
            raise GlossaryError(
                f"line {entry['line']}: '{entry['term']}' gets the same web address as the entry "
                f"on line {seen[entry['id']]}. Add the meaning in parentheses to tell them apart.")
        seen[entry["id"]] = entry["line"]
        first = re.sub(r"[^A-Za-z0-9]", "", entry["term"])[0].upper()
        expected = "0-9" if first.isdigit() else first
        if entry["letter"].upper() != expected:
            raise GlossaryError(
                f"line {entry['line']}: '{entry['term']}' is under the heading "
                f"'{entry['letter']}' but belongs under '{expected}'.")


# ---------- linking ----------

class Linker:
    def __init__(self, entries):
        self.exact = {e["term"].lower(): e["id"] for e in entries}
        self.exact_case = {e["term"]: e["id"] for e in entries}
        self.by_base = {}
        self.forms = {}
        for entry in entries:
            base, extra = split_term(entry["term"])
            self.by_base.setdefault(base.lower(), []).append(entry["id"])
            if extra is None:
                names = [base]
            elif same_thing(base, extra):
                names = [base, extra]
                self.by_base.setdefault(extra.lower(), []).append(entry["id"])
            else:
                names = []
            for name in names:
                if name not in NO_AUTO_LINK:
                    self.forms.setdefault(name, entry["id"])
        for name, term in AUTO_LINK_AS.items():
            if term not in self.exact_case:
                raise GlossaryError(f"build.py: AUTO_LINK_AS names '{term}', which has no entry.")
            self.forms[name] = self.exact_case[term]
        parts = []
        # Longest first, so "primary key" wins over "key".
        for name in sorted(self.forms, key=len, reverse=True):
            pattern = re.escape(name)
            # Names with a capital letter must match exactly: REST is not "rest".
            if name == name.lower():
                pattern = "[%s%s]" % (name[0].upper(), name[0]) + re.escape(name[1:]) \
                    if name[0].isalpha() else pattern
            parts.append(pattern)
        self.pattern = re.compile(
            r"(?:" + "|".join(re.escape(p) for p in PLAIN_PHRASES) + r")\b"
            r"|(?<![\w/-])(" + "|".join(parts) + r")(?:e?s)?(?![\w/]|-\w)")

    def lookup(self, name):
        name = name.strip()
        if name in self.exact_case:
            return self.exact_case[name]
        if name.lower() in self.exact:
            return self.exact[name.lower()]
        ids = self.by_base.get(name.lower(), [])
        return ids[0] if len(ids) == 1 else None

    def form_id(self, text):
        return self.forms.get(text) or self.forms.get(text[0].lower() + text[1:])

    def pieces(self, text, own_id=None, auto=True):
        """Split text into plain strings, {"code": ...}, {"em": ...} and
        {"text": ..., "to": id} pieces. The page builds its elements from
        these, so nothing in glossary.md is ever run as HTML."""
        out, used = [], {own_id}
        chunks = re.split(r"(`[^`]+`|(?<![\w*])\*[^*\s][^*]*\*(?![\w*]))", text)
        # Links written on purpose come first, so that they are never repeated.
        for chunk in chunks:
            if len(chunk) > 2 and chunk[0] == chunk[-1] == "*":
                used.add(self.lookup(chunk[1:-1]))
        for chunk in chunks:
            if not chunk:
                continue
            if chunk[0] == "`" and len(chunk) > 2:
                out.append({"code": chunk[1:-1]})
            elif chunk[0] == "*" and len(chunk) > 2 and chunk[-1] == "*":
                inner = chunk[1:-1]
                target = self.lookup(inner)
                out.append({"text": inner, "to": target} if target else {"em": inner})
            elif not auto:
                out.append(chunk)
            else:
                last = 0
                for match in self.pattern.finditer(chunk):
                    if not match[1]:  # one of the PLAIN_PHRASES
                        continue
                    target = self.form_id(match[1])
                    if target in used:
                        continue
                    used.add(target)
                    if match.start() > last:
                        out.append(chunk[last:match.start()])
                    out.append({"text": match[0], "to": target})
                    last = match.end()
                if last < len(chunk):
                    out.append(chunk[last:])
        return out


def plain(text):
    """The text without Markdown marks, for searching."""
    return re.sub(r"[`]|(?<![\w*])\*(?=\S)|(?<=\S)\*(?![\w*])", "", text)


def build(text):
    entries = parse(text)
    add_ids(entries)
    linker = Linker(entries)
    result, ids = [], {e["id"] for e in entries}
    for entry in entries:
        base, extra = split_term(entry["term"])
        names = [base] + ([extra] if extra and same_thing(base, extra) else [])
        item = {
            "id": entry["id"],
            "term": entry["term"],
            "letter": entry["letter"],
            "names": names,
            # Shorter addresses that also work: #branch for #branch-version-control.
            "aliases": sorted({slugify(n) for n in names} - ids),
            "definition": linker.pieces(entry["definition"], entry["id"]),
            "search": plain(entry["definition"]),
        }
        if "example" in entry:
            item["example"] = linker.pieces(entry["example"], entry["id"], auto=False)
        if "note" in entry:
            item["note"] = linker.pieces(entry["note"], entry["id"], auto=False)
        # Other entries for the same word: "index (array)" and "index (database)".
        same = [i for i in linker.by_base[base.lower()] if i != entry["id"]]
        if same:
            item["sameWord"] = same
        result.append(item)
    return result


def main():
    try:
        result = build(SOURCE.read_text(encoding="utf-8"))
    except GlossaryError as problem:
        sys.exit(f"The glossary was not built.\nglossary.md, {problem}"
                 if str(problem).startswith("line") else f"The glossary was not built.\n{problem}")
    TARGET.write_text(
        "[\n" + ",\n".join(json.dumps(e, ensure_ascii=False) for e in result) + "\n]\n",
        encoding="utf-8")
    links = sum(1 for e in result for p in e["definition"] if isinstance(p, dict) and "to" in p)
    print(f"Built site/glossary.json: {len(result)} entries, {links} links between them.")


if __name__ == "__main__":
    main()
