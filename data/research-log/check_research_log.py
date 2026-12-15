#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Check sources.json: well-formed records, and agreement with the research notes that cite them.

Usage: python3 -I data/research-log/check_research_log.py
Standard library only; makes no network requests. Exit code 1 means something needs fixing.
It checks that every external link in each research note has a record, and that every record's
link appears in the notes it names. It can't tell whether a source says what the note says it does.
"""
import json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
KINDS = {"hn_story", "hn_comment", "reddit_thread", "news_article", "blog", "vendor_blog", "vendor_research",
         "government_guidance", "government_statement"}
READ = {"full", "top_two_levels", "first_page_default_order", "cited_comment", "search_excerpt", "summary",
        "as_reported", "search_excerpt_as_reported", "linked"}
REQUIRED = ("id", "kind", "title", "url", "published", "research_date", "used_in", "findings")
DATE = re.compile(r"^\d{4}(-\d{2}(-\d{2})?)?$")
LINK = re.compile(r"\]\((https?://[^)\s]+)\)")
OWN = "github.com/CloudSecurityAlliance/"


def check(doc, root=ROOT):
    errors, seen, by_note = [], set(), {}
    notes = doc.get("notes", {})
    for r in doc.get("records", []):
        rid = r.get("id", "?")
        errors += [f"{rid}: missing {k}" for k in REQUIRED if k not in r]
        if rid in seen:
            errors.append(f"{rid}: duplicate id")
        seen.add(rid)
        if r.get("kind") not in KINDS:
            errors.append(f"{rid}: unknown kind {r.get('kind')!r}")
        how = r.get("coverage", r.get("access"))
        if how not in READ:
            errors.append(f"{rid}: coverage or access must be one of {sorted(READ)}")
        for k in ("published", "research_date", "read_on"):
            v = r.get(k)
            if v is not None and not DATE.match(str(v)):
                errors.append(f"{rid}: {k} {v!r} isn't YYYY, YYYY-MM or YYYY-MM-DD")
        if not str(r.get("url", "")).startswith("https://"):
            errors.append(f"{rid}: url must be https")
        for note in r.get("used_in", []):
            if note not in notes:
                errors.append(f"{rid}: used_in {note!r} isn't listed in notes")
            by_note.setdefault(note, set()).add(r.get("url"))
    for note in notes:
        path = root / note
        if not path.exists():
            errors.append(f"{note}: research note not found")
            continue
        linked = {u for u in LINK.findall(path.read_text()) if OWN not in u}
        logged = by_note.get(note, set())
        errors += [f"{note}: links {u} but no record says it was used there" for u in sorted(linked - logged)]
        errors += [f"{note}: a record says it was used here, but the note doesn't link {u}" for u in sorted(logged - linked)]
    return errors


def main():
    errors = check(json.loads((HERE / "sources.json").read_text()))
    for e in errors:
        print(e)
    print(f"{len(errors)} problem(s)" if errors else "research log OK")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
