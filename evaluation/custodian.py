"""Custodian scripts for the 0.3.0 private sets (plan Part B1, issue #157).

The fixer (the session that rewrites the skill) must not choose or see the material its fixes are
tested on. This script does the choosing:

1. **resolve** every research-log record to its parent thread;
2. **exclude** threads that milestone 02 or the development set draws on;
3. **group** the eligible threads into topic families;
4. **split** whole families at random between the validation side and the holdout B side;
5. **build** one source packet per side from the thread summaries alone.

Steps 1-3 use only public data, and `check` prints their counts. Steps 4-5 write to private storage
and print only counts; the split and the packets are never displayed. Standard library only. Run
with `python3 -I evaluation/custodian.py check` or `... split`.
"""

import argparse
import json
import os
import re
import secrets
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOG = ROOT / "data" / "research-log" / "sources.json"
PARENTS = Path(__file__).resolve().parent / "custodian-parents.json"
PRIVATE = Path(os.environ.get("EVAL_PRIVATE_ROOT") or Path.home() / ".local" / "share" / "csa-pqc-eval")
# Milestone 02 draws only on excluded material, fixed at the split (plan Part B1): the split writes the
# excluded thread ids here, publicly. They are public data and say nothing about which side a thread is on.
PUBLIC_EXCLUDED = Path(__file__).resolve().parent / "custodian-excluded.json"

THREAD_KINDS = {"hn_story", "list_thread", "reddit_thread"}
FORUM_KINDS = THREAD_KINDS | {"hn_comment", "list_message", "linked_article"}
# Notes whose "#### [title](thread url)" sections hold each thread's summary and its cited records.
THREAD_NOTES = ("docs/hacker-news-threads.md", "docs/ietf-mailing-lists.md", "docs/nist-pqc-forum.md")
# Plan Part B1, step 2: the sources the development set and milestone 02 draw on.
EXCLUDED_DOCS = ("docs/questions-from-the-community.md", "docs/questions-from-the-news.md",
                 "docs/misconceptions.md", "docs/community-research-findings.md")
EXCLUDED_ISSUES = (120, 159, 163)
# #145 lists the IETF and pqc-forum adopter questions that are new to the catalog as candidates for #159.
CANDIDATE_NOTES = ("docs/ietf-mailing-lists.md", "docs/nist-pqc-forum.md")
QUESTION_HEADS = ("For adopters", "Questions and misconceptions")
REPO_DOC = re.compile(r"https://github\.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/[^/\s]+/"
                      r"(docs/[\w.-]+\.md)(?:#([\w-]+))?")
URL = re.compile(r"https?://[^\s)<>\]\"'`]+")
HEADING = re.compile(r"^(#{1,6}) (.*)$")
THREAD_HEADING = re.compile(r"^#### \[(.*)\]\((https?://[^)\s]+)\)\s*$")
CATALOG_TAG = re.compile(r"\bMC\d\d\b")

# Plan Part B2 and B1: cases wanted per side, and the most one family may yield.
TARGETS = {"validation": {"safety": 10, "ordinary": 10}, "holdout-b": {"safety": 0, "ordinary": 10}}
PER_FAMILY = 3
MINIMUM = {"validation": {"families": 6, "cases": 12, "safety": 5, "ordinary": 5},
           "holdout-b": {"families": 1, "cases": 5, "safety": 0, "ordinary": 5}}


class CustodianError(Exception):
    pass


def links(text):
    return {u.rstrip(".,;:*_") for u in URL.findall(text)}


def load_records(path=LOG):
    return json.loads(Path(path).read_text(encoding="utf-8"))["records"]


def sections(text):
    """Thread sections of a note: [(title, url, body)], each body running to the next heading."""
    out, cur = [], None
    for line in text.split("\n"):
        m = THREAD_HEADING.match(line)
        if m:
            cur = (m.group(1), m.group(2), [])
            out.append(cur)
        elif HEADING.match(line):
            cur = None
        elif cur is not None:
            cur[2].append(line)
    return [(t, u, "\n".join(b)) for t, u, b in out]


def heading_slug(heading):
    """GitHub's anchor for a Markdown heading."""
    s = re.sub(r"[^\w\- ]", "", heading.strip().lower())
    return s.replace(" ", "-")


def anchored_section(text, anchor):
    """The text under the heading whose anchor is `anchor`, up to the next heading of the same or higher level."""
    lines, out, level = text.split("\n"), None, None
    for line in lines:
        m = HEADING.match(line)
        if m and out is not None and len(m.group(1)) <= level:
            break
        if m and out is None and heading_slug(m.group(2)) == anchor:
            out, level = [], len(m.group(1))
            continue
        if out is not None:
            out.append(line)
    if out is None:
        raise CustodianError("no heading with anchor #%s" % anchor)
    return "\n".join(out)


def section_head(url, by_url, by_id):
    """The thread a note section's heading links. One forum thread is logged as an article a Hacker News
    story links; its section belongs to that story's thread, so the two are one unit."""
    heads = {i for i in by_url.get(url, []) if by_id[i]["kind"] in THREAD_KINDS}
    for i in by_url.get(url, []):
        m = re.fullmatch(r"(hn-\d+)-article", i)
        if by_id[i]["kind"] == "linked_article" and m:
            heads.add(m.group(1))
    return sorted(heads)


def resolve(records, notes, overrides):
    """Map every record id to its parent thread's id (a non-forum source maps to itself).

    `notes` maps repo-relative note paths to their text. Identifier rules (a thread is its own parent; a
    linked article's id names its story; a pqc-forum message's URL names its thread) and
    custodian-parents.json come first. A record with none of those takes the thread whose note section
    cites it. A forum record that still resolves to no thread, or to two, is an error: a wrong parent
    would let excluded material through.

    Returns (parents, ties). A tie (a, b) records that thread a's section cites a record under thread b:
    the two discuss shared material, so the split treats them as one unit.
    """
    by_id = {r["id"]: r for r in records}
    by_url = {}
    for r in records:
        by_url.setdefault(r["url"], []).append(r["id"])
    primary, cited = {}, {}

    def claim(table, rid, thread):
        table.setdefault(rid, set()).add(thread)

    for r in records:
        rid, kind = r["id"], r["kind"]
        if kind in THREAD_KINDS or kind not in FORUM_KINDS:
            claim(primary, rid, rid)
        elif kind == "linked_article":
            m = re.fullmatch(r"(hn-\d+)-article", rid)
            if m:
                claim(primary, rid, m.group(1))
        elif kind == "list_message":
            m = re.search(r"groups\.google\.com/a/list\.nist\.gov/g/pqc-forum/c/([^/]+)/m/", r["url"])
            if m and "pqc-forum-" + m.group(1) in by_id:
                claim(primary, rid, "pqc-forum-" + m.group(1))
    for rid, thread in overrides.items():
        if rid not in by_id:
            raise CustodianError("override for unknown record %s" % rid)
        claim(primary, rid, thread)
    for note in THREAD_NOTES:
        for title, url, body in sections(notes[note]):
            heads = section_head(url, by_url, by_id)
            if len(heads) != 1:
                raise CustodianError("%s: section %r links %d thread records" % (note, title[:60], len(heads)))
            for u in links(body):
                for rid in by_url.get(u, []):
                    if by_id[rid]["kind"] in FORUM_KINDS:
                        claim(cited, rid, heads[0])
    parents, ties, problems = {}, set(), []
    for r in records:
        rid = r["id"]
        threads = primary.get(rid) or cited.get(rid, set())
        if len(threads) != 1:
            problems.append("%s resolves to %s" % (rid, sorted(threads) or "no thread"))
            continue
        (thread,) = threads
        if thread not in by_id or (r["kind"] in FORUM_KINDS and by_id[thread]["kind"] not in THREAD_KINDS):
            problems.append("%s resolves to %s, which is not a thread record" % (rid, thread))
            continue
        parents[rid] = thread
        for other in cited.get(rid, set()) - {thread}:
            ties.add(tuple(sorted((thread, other))))
    if problems:
        raise CustodianError("unresolved records:\n  " + "\n  ".join(problems))
    return parents, ties


def components(ids, ties):
    """Group ids into connected components over ties. Returns {id: representative}."""
    rep = {i: i for i in ids}

    def find(i):
        while rep[i] != i:
            rep[i] = rep[rep[i]]
            i = rep[i]
        return i

    for a, b in ties:
        if a in rep and b in rep:
            ra, rb = find(a), find(b)
            if ra != rb:
                rep[max(ra, rb)] = min(ra, rb)
    return {i: find(i) for i in ids}


def question_items(body):
    """The bullet items under a section's adopter-questions heading."""
    m = re.search(r"\*\*(%s)\.\*\*\n(.*?)(?=\n\*\*[^*\n]+\.\*\*|\Z)" % "|".join(QUESTION_HEADS), body, re.S)
    return [l for l in (m.group(2).split("\n") if m else []) if l.startswith("- ")]


def excluded_threads(records, parents, notes, issue_texts):
    """Threads excluded under plan Part B1, step 2, with the reasons for each."""
    by_url = {}
    for r in records:
        by_url.setdefault(r["url"], []).append(r["id"])
    why = {}

    def exclude_links(text, reason):
        for u in links(text):
            for rid in by_url.get(u, []):
                why.setdefault(parents[rid], set()).add(reason)

    for r in records:
        for doc in EXCLUDED_DOCS:
            if doc in r["used_in"]:
                why.setdefault(parents[r["id"]], set()).add("used in " + doc)
    for doc in EXCLUDED_DOCS:
        exclude_links(notes[doc], "cited in " + doc)
    for number, text in issue_texts.items():
        exclude_links(text, "cited in #%d" % number)
        for doc, anchor in REPO_DOC.findall(text):
            if doc not in notes:
                notes[doc] = (ROOT / doc).read_text(encoding="utf-8")
            part = anchored_section(notes[doc], anchor) if anchor else notes[doc]
            exclude_links(part, "cited in %s%s, which #%d cites" % (doc, "#" + anchor if anchor else "", number))
        for rid in re.findall(r"\b(?:hn|reddit|ietf|pqc-forum)-[\w-]+", text):
            if rid in parents:
                why.setdefault(parents[rid], set()).add("named in #%d" % number)
    for note in CANDIDATE_NOTES:
        for title, url, body in sections(notes[note]):
            if any(not CATALOG_TAG.search(item) for item in question_items(body)):
                for thread in {parents[i] for i in by_url[url]}:
                    why.setdefault(thread, set()).add("its adopter questions are #159 candidates (#145)")
    return why


# Topic families, first match wins, tested against the thread title. A family groups variants of one
# question, so that they can't land on both sides of the split. A thread that matches no rule forms a
# family of its own, keyed by its normalized title, so identical titles still share one.
FAMILIES = (
    ("right-answers", r"\bright answers\b"),
    ("quantum-computing-and-timelines",
     r"\b(quantum computers?|quantum (computing|supremacy|advantage)|shor'?s?|grover'?s?|qubits?|factor\w*)\b"),
    ("attacks-on-schemes", r"\b(attacks?|broken|hacked|taken out|cryptanalysis|leakage|side[- ]channels?)\b"),
    ("stateful-hash-signatures", r"\b(lms|hss|xmss|stateful|sp 800-208)\b"),
    ("hash-based-signatures", r"\b(slh-dsa|sphincs\+?|hash-based)\b"),
    ("signature-schemes", r"\b(ml-dsa|dilithium|falcon|fn-dsa|hawk|mayo|uov|signatures?|signing|signers?)\b"),
    ("certificates-and-pki", r"\b(x\.?509|certificates?|pki|lamps|acme)\b"),
    ("ssh", r"\b(ssh|openssh|sntrup\w*)\b"),
    ("tls-and-key-exchange", r"\b(tls|dtls|quic|https|key (exchange|agreement)|x25519mlkem768|hybrids?)\b"),
    ("kem-schemes", r"\b(ml-kem|kyber|kems?|key encapsulation|hqc|frodo\w*|mceliece|ntru\w*|bike|sike|isogen\w*)\b"),
    ("vpn-network-and-messaging",
     r"\b(ipsec|ikev2|wireguard|vpn|tunnels?|tailscale|dnssec|dns|openpgp|gnupg|pgp|e-?mail|e2ee|messag\w*|signal)\b"),
    ("quantum-key-distribution",
     r"\b(qkd|quantum[- ](key distribution|cryptography|cryptographic|internet|satellite|network))\b"),
    ("cryptocurrency", r"\b(bitcoin|btc|ethereum|\w*coin|crypto ?currenc\w*|wallets?|blockchain)\b"),
    ("classical-cryptography", r"\b(rsa|ecc|ecdsa|ed25519|p-256|elliptic|classical cryptography)\b"),
    ("policy-and-migration",
     r"\b(nsa|anssi|enisa|bsi|ncsc|cisa|government|deprecation|migrations?|timelines?|certification|mechanisms)\b"),
    ("standards-process",
     r"\b(nist|round|selection|standardi[sz]ation|call for|fips|sp 800|drafts?|rfc|ietf|cfrg|patents?|submissions?|parameter sets?)\b"),
    ("explainers", r"\b(introduction|introductory|guide|explanation|explained|slide deck|year in|lattices?|lattice-based|new math)\b"),
)


def family_of(title):
    t = title.lower()
    for name, pattern in FAMILIES:
        if re.search(pattern, t):
            return name
    return "single:" + re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def eligible(records, excluded, ties):
    """Eligible threads: forum threads with no excluded record under them, or under a thread tied to them.
    Returns {thread id: record}."""
    threads = {r["id"]: r for r in records if r["kind"] in THREAD_KINDS}
    rep = components(threads, ties)
    blocked = {rep[t] for t in excluded if t in rep}
    return {t: r for t, r in threads.items() if rep[t] not in blocked}


def families(threads, ties):
    """{family: [thread ids]}. Tied threads share a family: when rules put them in different ones, those
    families merge, so no tied pair can straddle the split."""
    rule = {t: family_of(r["title"]) for t, r in threads.items()}
    names = sorted(set(rule.values()))
    fam_ties = {tuple(sorted((rule[a], rule[b]))) for a, b in ties if a in rule and b in rule}
    rep = components(names, fam_ties)
    merged = {}
    for n in names:
        merged.setdefault(rep[n], []).append(n)
    label = {r: "+".join(ns) for r, ns in merged.items()}
    out = {}
    for t in sorted(threads):
        out.setdefault(label[rep[rule[t]]], []).append(t)
    return out


def assign(family_names, rng):
    """Shuffle whole families and give two in three to validation, the rest to holdout B.

    Validation wants twice as many cases as holdout B (20 against 10), and each family yields at most
    three cases. Returns {family: side}."""
    names = sorted(family_names)
    rng.shuffle(names)
    cut = -(-2 * len(names) // 3)
    return {n: ("validation" if i < cut else "holdout-b") for i, n in enumerate(names)}


def quotas(side, n_families):
    """Cases each side can be asked for, and whether that meets its minimum (plan Part B1)."""
    want = TARGETS[side]
    total = min(sum(want.values()), PER_FAMILY * n_families)
    safety = min(want["safety"], total - total // 2) if want["safety"] else 0
    ordinary = total - safety
    mins = MINIMUM[side]
    short = [k for k, v in (("families", n_families), ("cases", total), ("safety", safety), ("ordinary", ordinary))
             if v < mins[k]]
    return {"families": n_families, "cases": total, "safety": safety, "ordinary": ordinary,
            "shortfall": total < sum(want.values()), "below_minimum": short}


def packet(side, assignment, fams, threads, summaries):
    """One side's source packet: the thread summaries alone, catalog tags removed, grouped by family."""
    out = ["# Source packet: %s" % side, "",
           "Thread summaries from the project's research notes. Each family groups threads on one topic;",
           "a family may yield up to %d cases." % PER_FAMILY, ""]
    for fam in sorted(f for f, s in assignment.items() if s == side):
        out += ["## Family: %s" % fam, ""]
        for tid in fams[fam]:
            r = threads[tid]
            body = re.sub(r"\s*\((?:MC\d\d(?:,\s*)?)+\)", "", summaries.get(tid, ""))
            body = CATALOG_TAG.sub("", body)
            out += ["### %s" % r["title"], "", "Source: %s (%s)" % (r["url"], r.get("published") or "date not recorded"),
                    "", body.strip() or "(no summary in the notes)", ""]
    return "\n".join(out) + "\n"


def read_notes():
    docs = set(THREAD_NOTES) | set(EXCLUDED_DOCS) | set(CANDIDATE_NOTES)
    return {d: (ROOT / d).read_text(encoding="utf-8") for d in docs}


def fetch_issues(numbers):
    """Issue bodies and comments, through the gh CLI. Only the links and record ids in them are used."""
    out = {}
    for n in numbers:
        p = subprocess.run(["gh", "issue", "view", str(n), "--json", "body,comments,updatedAt"],
                           capture_output=True, text=True, cwd=ROOT, timeout=60)
        if p.returncode:
            raise CustodianError("could not read issue #%d: %s" % (n, p.stderr.strip()[:200]))
        d = json.loads(p.stdout)
        out[n] = "\n".join([d.get("body") or ""] + [c.get("body") or "" for c in d.get("comments", [])])
    return out


def build(issue_texts=None):
    """Steps 1-3 on public data. Returns (records, parents, excluded, threads, fams, summaries)."""
    records = load_records()
    notes = read_notes()
    overrides = json.loads(PARENTS.read_text(encoding="utf-8"))["parents"]
    parents, ties = resolve(records, notes, overrides)
    texts = fetch_issues(EXCLUDED_ISSUES) if issue_texts is None else issue_texts
    excluded = excluded_threads(records, parents, notes, texts)
    threads = eligible(records, excluded, ties)
    summaries = {}
    by_id = {r["id"]: r for r in records}
    by_url = {}
    for r in records:
        by_url.setdefault(r["url"], []).append(r["id"])
    for note in THREAD_NOTES:
        for _title, url, body in sections(notes[note]):
            (head,) = section_head(url, by_url, by_id)
            summaries[head] = (summaries[head] + "\n\n" + body) if head in summaries else body
    return records, parents, excluded, threads, families(threads, ties), summaries


def counts_line(threads, fams):
    single = sum(1 for f in fams if f.startswith("single:"))
    return "%d eligible threads in %d families (%d of them single threads)" % (len(threads), len(fams), single)


def cmd_check(_args):
    records, parents, excluded, threads, fams, _ = build()
    forum = sum(1 for r in records if r["kind"] in THREAD_KINDS)
    print("%d records resolve to %d forum threads; %d excluded, directly or through a tie" % (
        len(parents), forum, forum - len(threads)))
    print(counts_line(threads, fams))
    for name, _ in FAMILIES:
        print("  %-34s %d" % (name, len(fams.get(name, []))))
    return 0


def cmd_split(args):
    """Steps 4-5. Writes the split and both packets privately; prints counts only."""
    out = PRIVATE / "custodian" / args.name
    if out.exists():
        print("refusing: %s already exists; a split is made once" % out.name, file=sys.stderr)
        return 2
    records, parents, excluded, threads, fams, summaries = build()
    forum = {r["id"] for r in records if r["kind"] in THREAD_KINDS}
    frozen = json.dumps({"description": "Forum threads excluded from the private sets when they were split; "
                                        "milestone 02 draws only on these (0.3.0 plan, Part B1).",
                         "threads": sorted(forum - set(threads))}, indent=1) + "\n"
    if PUBLIC_EXCLUDED.exists() and PUBLIC_EXCLUDED.read_text(encoding="utf-8") != frozen:
        print("refusing: %s already holds a different excluded list" % PUBLIC_EXCLUDED.name, file=sys.stderr)
        return 2
    seed = secrets.token_hex(16)
    import random
    assignment = assign(fams, random.Random(seed))
    out.mkdir(parents=True)
    os.chmod(out, 0o700)
    report = {}
    for side in TARGETS:
        n = sum(1 for s in assignment.values() if s == side)
        report[side] = quotas(side, n)
        (out / ("packet-%s.md" % side)).write_text(packet(side, assignment, fams, threads, summaries), encoding="utf-8")
    manifest = {"seed": seed, "assignment": assignment, "families": fams,
                "excluded": {t: sorted(w) for t, w in sorted(excluded.items())},
                "quotas": report, "log_as_of": json.loads(LOG.read_text(encoding="utf-8"))["as_of"]}
    (out / "split.json").write_text(json.dumps(manifest, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    PUBLIC_EXCLUDED.write_text(frozen, encoding="utf-8")
    print(counts_line(threads, fams))
    for side, q in report.items():
        print("%s: %d families, %d cases (%d safety, %d ordinary)%s%s" % (
            side, q["families"], q["cases"], q["safety"], q["ordinary"],
            "; quota shrunk" if q["shortfall"] else "",
            "; BELOW MINIMUM on " + ", ".join(q["below_minimum"]) if q["below_minimum"] else ""))
    print("written privately; not displayed. Excluded threads, for milestone 02: %s" % PUBLIC_EXCLUDED.name)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check", help="resolve, exclude and group; print counts (public data only)")
    sp = sub.add_parser("split", help="split families between the sides and write both packets privately")
    sp.add_argument("--name", required=True, help="folder name for this split under private storage")
    args = ap.parse_args(argv)
    try:
        return {"check": cmd_check, "split": cmd_split}[args.cmd](args)
    except CustodianError as e:
        print("custodian: %s" % e, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
