#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Check sources.json: well-formed records, and agreement with the research notes that cite them.

Usage: python3 -I data/research-log/check_research_log.py
Standard library only; makes no network requests. Exit code 1 means something needs fixing.
It checks that every external link in each research note has a record, and that every record's
link (or, for a source named without a link, its name) appears in the notes it names.
It can't tell whether a source says what the note says it does.
"""
import datetime, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
NOTES = {"docs/questions-from-the-community.md", "docs/questions-from-the-news.md", "docs/hacker-news-threads.md",
         "docs/ietf-mailing-lists.md",
         "docs/nist-pqc-forum.md", "docs/community-research-findings.md"}
FORUM = {"hn_story", "hn_comment", "reddit_thread", "list_thread", "list_message"}
OTHER = {"news_article", "blog", "vendor_blog", "vendor_research", "government_guidance", "government_statement",
         "linked_article"}
COVERAGE = {"hn_story": {"question_extraction", "full_tree"}, "hn_comment": {"cited_comment"},
            "list_thread": {"digest_all_messages", "digest_sample"}, "list_message": {"cited_message"},
            "reddit_thread": {"first_page_default_order"}}
LATER_ONLY = {"from_summary"}  # a later note that used only an earlier note's summary of the source
ACCESS = {"full", "summary", "search_excerpt", "as_reported", "search_excerpt_as_reported", "cited_by_name",
          "excerpt", "not_retrieved", "sampled_digest"}
REQUIRED = ("id", "kind", "title", "url", "published", "research_date", "used_in", "findings")
AUTO = re.compile(r"<(https?://[^>\s]+)>")
URL = re.compile(r"https?://[^\s)<>\]\"'`]+")
OWN = re.compile(r"^https://(github\.com|raw\.githubusercontent\.com)/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance(?:[/?#]|$)")


def inline_links(text):
    """URLs in [text](url) links, keeping nested balanced parentheses; returns (urls, text with them removed)."""
    urls, out, i = [], [], 0
    while True:
        hits = [h for h in (text.find("](http://", i), text.find("](https://", i)) if h >= 0]
        k = min(hits) if hits else -1
        if k < 0:
            out.append(text[i:])
            return urls, "".join(out)
        j, depth = k + 2, 1
        while j < len(text) and depth and not text[j].isspace():
            depth += {"(": 1, ")": -1}.get(text[j], 0)
            j += 1
        if depth == 0:
            urls.append(text[k + 2:j - 1])
            out.append(text[i:k + 1])
        else:
            out.append(text[i:j])
        i = j


def links(text):
    """External URLs in Markdown text: inline, autolinked, reference-style or bare."""
    inline, text = inline_links(text)
    auto = AUTO.findall(text)
    rest = {u.rstrip(".,;:*_") for u in URL.findall(AUTO.sub(" ", text))}  # bare URLs: drop closing punctuation and emphasis
    return {u for u in set(inline) | set(auto) | rest if not OWN.match(u)}


def valid_date(v):
    for fmt in ("%Y-%m-%d", "%Y-%m", "%Y"):
        try:
            datetime.datetime.strptime(v, fmt)
            return len(v) == len(datetime.datetime.strptime(v, fmt).strftime(fmt))
        except (TypeError, ValueError):
            continue
    return False


def check_record(r):
    rid = r.get("id") if isinstance(r.get("id"), str) else repr(r.get("id"))
    errors = [f"{rid}: missing {k}" for k in REQUIRED if k not in r]
    for k in ("id", "kind", "title", "url", "outlet", "platform", "subreddit", "note", "cited_as"):
        if k in r and not isinstance(r[k], str):
            errors.append(f"{rid}: {k} must be a string")
    kind = r.get("kind") if isinstance(r.get("kind"), str) else None
    fa = r.get("finding_access", {})
    if not isinstance(fa, dict):
        errors.append(f"{rid}: finding_access must be an object")
        fa = {}
    findings = r.get("findings") if isinstance(r.get("findings"), list) else []
    for f, a in fa.items():
        if not isinstance(a, str) or a not in ACCESS or f not in findings:
            errors.append(f"{rid}: finding_access {f}: {a} must name one of its findings and a valid access")
    if kind in FORUM:
        cov0 = r.get("coverage")
        if not isinstance(cov0, str) or cov0 not in COVERAGE[kind]:
            errors.append(f"{rid}: {kind} needs coverage, one of {sorted(COVERAGE[kind])}")
        later = r.get("later_coverage", {})
        if not isinstance(later, dict):
            errors.append(f"{rid}: later_coverage must be an object")
            later = {}
        used = r.get("used_in") if isinstance(r.get("used_in"), list) else []
        if len(set(map(str, used))) != len(used):
            errors.append(f"{rid}: used_in names a note twice")
        for note, cov in later.items():
            if note not in used[1:] or not isinstance(cov, str) or cov not in COVERAGE[kind] | LATER_ONLY:
                errors.append(f"{rid}: later_coverage {note}: {cov!r} must name a later note in used_in and a coverage for {kind}")
        for note in used[1:]:
            if note not in later:
                errors.append(f"{rid}: later_coverage must give {note}'s coverage; coverage is the first note's")
    elif kind in OTHER:
        if r.get("access") not in ACCESS:
            errors.append(f"{rid}: sources other than forums need access, one of {sorted(ACCESS)}")
    else:
        errors.append(f"{rid}: unknown kind {kind!r}")
    if (r.get("access") == "cited_by_name") != ("cited_as" in r):
        errors.append(f"{rid}: access cited_by_name and cited_as go together")
    elif "cited_as" in r and len(str(r["cited_as"]).strip()) < 6:
        errors.append(f"{rid}: cited_as must be a distinctive name, at least six characters, as the note writes it")
    for k in ("published", "research_date", "read_on"):
        v = r.get(k)
        if v is not None and not valid_date(v):
            errors.append(f"{rid}: {k} {v!r} isn't a real date as YYYY, YYYY-MM or YYYY-MM-DD")
    if r.get("research_date") is None and "research_date" in r:
        errors.append(f"{rid}: research_date can't be null")
    if not str(r.get("url", "")).startswith("https://"):
        errors.append(f"{rid}: url must be https")
    for k in ("used_in", "findings"):
        if k in r and not (isinstance(r[k], list) and all(isinstance(x, str) for x in r[k])):
            errors.append(f"{rid}: {k} must be a list of strings")
    if not r.get("used_in"):
        errors.append(f"{rid}: used_in can't be empty")
    return errors


def check(doc, root=ROOT, notes_required=NOTES):
    errors, ids, urls, linked_by_note, named = [], set(), {}, {}, []
    notes = doc.get("notes", {}) if isinstance(doc, dict) else {}
    records = doc.get("records", []) if isinstance(doc, dict) else []
    errors += [f"{n}: required research note missing from notes" for n in sorted(set(notes_required) - set(notes))]
    if isinstance(doc, dict) and not valid_date(doc.get("as_of")):
        errors.append(f"as_of {doc.get('as_of')!r} isn't a real date")
    if not records:
        errors.append("no records")
    for r in records:
        if not isinstance(r, dict):
            errors.append(f"record isn't an object: {r!r}")
            continue
        errors += check_record(r)
        rid = r.get("id") if isinstance(r.get("id"), str) else repr(r.get("id"))
        url = r.get("url") if isinstance(r.get("url"), str) else repr(r.get("url"))
        if rid in ids:
            errors.append(f"{rid}: duplicate id")
        ids.add(rid)
        if url in urls:
            errors.append(f"{rid}: same url as {urls[url]}")
        urls.setdefault(url, rid)
        for note in r.get("used_in", []) if isinstance(r.get("used_in"), list) else []:
            if note not in notes:
                errors.append(f"{rid}: used_in {note!r} isn't listed in notes")
            if r.get("cited_as"):
                named.append((rid, note, r["cited_as"]))
            else:
                linked_by_note.setdefault(note, set()).add(url)
    for note in notes:
        path = root / note
        if not path.exists():
            errors.append(f"{note}: research note not found")
            continue
        text = path.read_text()
        linked, logged = links(text), linked_by_note.get(note, set())
        if not logged and not any(n == note for _, n, _ in named):
            errors.append(f"{note}: no records cite this note")
        errors += [f"{note}: links {u} but no record says it was used there" for u in sorted(linked - logged)]
        errors += [f"{note}: a record says it was used here, but the note doesn't link {u}" for u in sorted(logged - linked)]
        errors += [f"{rid}: {note} doesn't name {name!r}" for rid, n, name in named if n == note and name not in text]
    return errors


def main():
    errors = check(json.loads((HERE / "sources.json").read_text()))
    for e in errors:
        print(e)
    print(f"{len(errors)} problem(s)" if errors else "research log OK")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
