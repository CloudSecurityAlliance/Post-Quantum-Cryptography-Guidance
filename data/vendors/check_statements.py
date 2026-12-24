#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Check statements.json, the register of vendor post-quantum statements, and keep index.md in step with it.

Usage: python3 data/vendors/check_statements.py [--write]
Without --write it reports problems and whether index.md is out of date. With --write it also rewrites index.md.
Standard library only, no network. Exit code 1 means something needs fixing.
It checks shape, consistency, links to the timeline and readiness records, and a few neutrality rules. It cannot
tell whether a source says what a record claims; a reader has to check that.
"""
import importlib.util, json, pathlib, re, sys, unicodedata, urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE / "statements.json"
INDEX = HERE / "index.md"
TIMELINES = HERE.parent / "migration-timelines.json"
READINESS = HERE.parent / "readiness" / "readiness.json"
BEGIN, END = "<!-- BEGIN GENERATED: check_statements.py -->", "<!-- END GENERATED -->"

# Shared helpers (dates, https addresses, Markdown cells and links) come from the readiness checker, so the two agree.
try:
    _spec = importlib.util.spec_from_file_location("check_readiness", HERE.parent / "readiness" / "check_readiness.py")
    cr = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(cr)
except Exception as e:  # without its helpers nothing can be checked; say why instead of a traceback
    sys.exit(f"check_statements.py needs data/readiness/check_readiness.py, which cannot be loaded: {e}")

# Functions, in the order the index shows them. The order is editorial (roughly, where trust starts), not a ranking.
FUNCTIONS = {
    "root_program": "Root programs and trust stores",
    "browser": "Browsers",
    "operating_system": "Operating systems",
    "cloud": "Cloud platforms",
    "cdn": "CDN and edge networks",
    "identity": "Identity providers",
    "certificate_authority": "Certificate authorities",
    "hsm": "HSMs and key management",
    "network_security": "Network security and VPN",
    "messaging": "Messaging",
    "payments": "Payments",
}
# Shown once in the index introduction, so it applies alike to every publisher with a P-256 entry, whatever its function.
P256_NOTE = ("Entries about CA certificates with P-256 keys describe an interim move to stronger classical algorithms, "
             "not post-quantum authentication: P-384 and RSA are still quantum-vulnerable.")
# How far a record has been taken from its statement; the note is shown in the record's row when it is not "full".
COVERAGE = {"full": None, "plans_only": "Recorded so far: plans only. The statement's capabilities and advice have not been taken yet."}
AUDIENCES = {"customers", "site_operators", "certificate_authorities", "administrators", "developers"}
FIELDS = ["id", "publisher", "functions", "source", "coverage", "plans", "capabilities", "advice", "reviewed_on", "revision_status", "supersedes"]
ITEM_FIELDS = {"plans": ["text", "by", "timeline_id"], "capabilities": ["text", "readiness_id"], "advice": ["text", "audience", "by"]}
GAP_FIELDS = ["subject", "functions", "searched_on", "note"]
TOP = ["schema_version", "as_of", "status", "description", "sources", "records", "sweeps", "gaps"]
SWEEP_FIELDS = ["function", "completed_on", "note"]
# A vendor's own praise stays out of the register. A short list on purpose: false alarms would teach people to ignore it.
PRAISE = re.compile(r"\b(?:industry[- ]leading|world'?s leading|market[- ]leading|leader(?:s|ship)?|best[- ]in[- ]class|world[- ]class|"
                    r"cutting[- ]edge|pioneer\w*|unmatched|unrivall?ed|seamless\w*|first to)\b", re.I)
# A gap is about our search, never about the vendor's plans. This catches some common phrasings, not every one.
GAP_VERDICT = re.compile(r"\b(?:no plans?|not planning|no roadmap|has(?: not|n't) published|silent|lacks?|lag(?:s|ged|ging|gards?)?|behind|"
                         r"fail\w*|ignor\w*|refus\w*|unprepared|not ready)\b", re.I)
PERIOD = re.compile(r"((?:19|20)[0-9]{2})(?:-(Q[1-4]|H[12]))?")
PERIOD_MONTHS = {"Q1": (1, 3), "Q2": (4, 6), "Q3": (7, 9), "Q4": (10, 12), "H1": (1, 6), "H2": (7, 12)}


def is_by(s):
    """When a plan applies: YYYY, YYYY-Qn, YYYY-Hn, YYYY-MM or YYYY-MM-DD."""
    return isinstance(s, str) and (PERIOD.fullmatch(s) is not None or (cr.is_month_or_date(s) and s[:2] in ("19", "20")))


def by_range(s):
    """First and last full date a valid 'by' value could mean."""
    m = PERIOD.fullmatch(s)
    if m and m.group(2):
        first, last = PERIOD_MONTHS[m.group(2)]
        return cr.date_range(f"{m.group(1)}-{first:02d}")[0], cr.date_range(f"{m.group(1)}-{last:02d}")[1]
    return cr.date_range(s)


def page_of(url):
    """A link's page, written one way: host in lower case, tracking (utm_) parameters and the trailing slash dropped."""
    try:
        u = urllib.parse.urlsplit(url.split("#", 1)[0])
        query = urllib.parse.urlencode([(k, v) for k, v in urllib.parse.parse_qsl(u.query, keep_blank_values=True) if not k.lower().startswith("utm_")])
        return urllib.parse.urlunsplit((u.scheme.lower(), u.netloc.lower(), u.path.rstrip("/"), query, ""))
    except ValueError:  # a malformed address is compared as written; the URL check reports it
        return url.split("#", 1)[0].rstrip("/")


def strip_fragment(url):
    """The page a link points at: no fragment, so citations match however they were written."""
    return page_of(url)


def cites(url, cited):
    """Whether a milestone citing `cited` cites this publication. Two fragments on one page are two announcements; a missing fragment on either side matches the page."""
    for c in cited:
        if strip_fragment(c) == strip_fragment(url) and ("#" not in c or "#" not in url or same_address(c) == same_address(url)):
            return True
    return False


def same_address(url):
    """One publication's address: the fragment is kept, because one page can carry several announcements (each under its own heading)."""
    frag = url.partition("#")[2]
    return page_of(url) + ("#" + frag if frag else "")


def load_links():
    """IDs, dates and source addresses of the records this register may link to, plus any reason they couldn't be read."""
    out = {"timeline": {}, "readiness": set(), "errors": []}
    try:
        t = json.loads(TIMELINES.read_text(encoding="utf-8"))
        t = t if isinstance(t, dict) else {}
        srcs = t.get("sources") if isinstance(t.get("sources"), dict) else {}
        urls = {sid: s["url"] for sid, s in srcs.items() if isinstance(s, dict) and isinstance(s.get("url"), str)}
        milestones = t.get("milestones") if isinstance(t.get("milestones"), list) else []
        if not srcs or not milestones:
            out["errors"].append("migration-timelines.json has no sources or no milestones, so timeline links can't be checked")
        for m in milestones:
            if not (isinstance(m, dict) and isinstance(m.get("id"), str)):
                continue  # one malformed milestone must not hide the others
            date = m.get("target_date") if cr.is_date(m.get("target_date")) else None
            year = date[:4] if date else (str(m["target_year"]) if type(m.get("target_year")) is int else None)
            quarter = m.get("target_quarter") if type(m.get("target_quarter")) is int and 1 <= m["target_quarter"] <= 4 else None
            month = m.get("target_month") if type(m.get("target_month")) is int and 1 <= m["target_month"] <= 12 else None
            ids = m.get("source_ids") if isinstance(m.get("source_ids"), list) else []
            out["timeline"][m["id"]] = {"urls": {urls.get(s, "") for s in ids if isinstance(s, str)}, "date": date, "year": year,
                                        "quarter": quarter, "month": month, "precision": m.get("date_precision") if isinstance(m.get("date_precision"), str) else None}
    except (OSError, UnicodeDecodeError, ValueError, RecursionError) as e:
        out["errors"].append(f"migration-timelines.json cannot be read, so timeline links can't be checked: {e}")
    try:
        r = json.loads(READINESS.read_text(encoding="utf-8"))
        recs = r.get("records") if isinstance(r, dict) and isinstance(r.get("records"), list) else []
        out["readiness"] = {x["id"] for x in recs if isinstance(x, dict) and isinstance(x.get("id"), str)}
    except (OSError, UnicodeDecodeError, ValueError, RecursionError) as e:
        out["errors"].append(f"readiness.json cannot be read, so readiness links can't be checked: {e}")
    return out


def words(label, s, bad):
    if not cr.text(s):
        bad.append(f"{label} must be non-empty text")
    elif PRAISE.search(s.replace("\u2019", "'")):  # a curly apostrophe must not hide "world's leading"
        bad.append(f"{label}: {PRAISE.search(s.replace(chr(0x2019), chr(39))).group(0)!r} is praise; describe what the source says, not how good it is")


def functions_ok(f):
    return isinstance(f, list) and f and all(isinstance(x, str) and x in FUNCTIONS for x in f) and len(set(f)) == len(f)


# Milestone precisions the link check understands; anything else is reported rather than matched by year.
KNOWN_PRECISIONS = {None, "day", "quarter_end", "year", "end_of_year", "mid_year"}


def check_plan_link(at, it, src, links, bad):
    tid = it["timeline_id"]
    if not isinstance(tid, str) or tid not in links["timeline"]:
        bad.append(f"{at}: timeline_id {tid!r} is not a milestone in migration-timelines.json")
        return
    m = links["timeline"][tid]
    if src and cr.is_https_url(src.get("url")) and not cites(src["url"], m["urls"]):
        bad.append(f"{at}: milestone {tid} does not cite this record's source ({src['url']}); link the statement it came from")
    by = it["by"]
    if not m["date"] and not m["year"]:
        bad.append(f"{at}: milestone {tid} has no usable target date or year, so the link can't be checked")
    elif by is None:
        bad.append(f"{at}: a plan linked to a milestone needs 'by'")
    elif is_by(by):
        # 'by' may be as precise as the milestone or coarser, never finer: finer would add precision the source lacks.
        if m["date"] and m["precision"] in ("day", None):  # a period's last day stored as a date is still the period
            first, last = by_range(by)
            if not first <= m["date"] <= last:
                bad.append(f"{at}: by {by} does not contain {m['date']}, the date of milestone {tid}")
        elif m["year"] and m["precision"] == "quarter_end" and m["quarter"]:
            ok = (m["year"], f"{m['year']}-Q{m['quarter']}", f"{m['year']}-H{1 if m['quarter'] <= 2 else 2}")
            if by not in ok:
                bad.append(f"{at}: by {by} must be one of {', '.join(ok)}, the period of milestone {tid} or a coarser one containing it")
        elif m["precision"] == "month":
            if not (m["year"] and m.get("month")):
                bad.append(f"{at}: milestone {tid} has month precision but no valid target_month (1-12), so the link can't be checked")
            elif m["date"]:
                bad.append(f"{at}: milestone {tid} has month precision but also a target_date; a month milestone leaves target_date null")
            else:
                y, mo = m["year"], m["month"]
                ok = (y, f"{y}-Q{(mo - 1) // 3 + 1}", f"{y}-H{1 if mo <= 6 else 2}", f"{y}-{mo:02d}")
                if by not in ok:
                    bad.append(f"{at}: by {by} must be one of {', '.join(ok)}, the month of milestone {tid} or a coarser period containing it")
        elif m["precision"] not in KNOWN_PRECISIONS:
            bad.append(f"{at}: milestone {tid} has date precision {m['precision']!r}, which this check doesn't know; add a rule for it")
        elif m["year"] and by != m["year"]:
            bad.append(f"{at}: by {by} must be {m['year']}, the year of milestone {tid}, at no finer precision")


def problems(doc, links=None):
    """Everything wrong with the document. Types are checked before values, so malformed input is reported, not crashed on."""
    links = load_links() if links is None else links
    if not isinstance(doc, dict):
        return ["top level: must be a JSON object"]
    bad = [f"top level: '{k}' must be {kind}" for k, ok, kind in (
        ("schema_version", cr.text, "non-empty text"), ("as_of", cr.is_date, "a YYYY-MM-DD date"),
        ("status", cr.text, "non-empty text"), ("description", cr.text, "non-empty text"),
        ("sources", lambda x: isinstance(x, dict), "an object"), ("records", lambda x: isinstance(x, list), "a list"),
        ("sweeps", lambda x: isinstance(x, list), "a list"), ("gaps", lambda x: isinstance(x, list), "a list")) if not ok(doc.get(k))]
    if bad:
        return bad
    if list(doc) != TOP:
        bad.append(f"top level: keys must be exactly {TOP}, in that order")
    bad += links.get("errors", [])
    sources = doc["sources"]
    good_sources = {}
    for sid, s in sources.items():
        if not isinstance(s, dict) or not set(cr.SOURCE_REQUIRED) <= set(s) or not set(s) <= set(cr.SOURCE_REQUIRED + cr.SOURCE_OPTIONAL):
            bad.append(f"source {sid}: needs exactly {cr.SOURCE_REQUIRED}, optionally {cr.SOURCE_OPTIONAL}")
            continue
        good_sources[sid] = s
        bad += [f"source {sid}: {k} must be non-empty text" for k in ("publisher", "label") if not cr.text(s[k])]
        if not cr.is_https_url(s["url"]):
            bad.append(f"source {sid}: url must be a full https address")
        bad += [f"source {sid}: {k} must be YYYY-MM or YYYY-MM-DD, or null" for k in ("published", "updated")
                if s[k] is not None and not cr.is_month_or_date(s[k])]
        if "date_note" in s and not cr.text(s["date_note"]):
            bad.append(f"source {sid}: date_note must be non-empty text when present")
        dates = [s[k] for k in ("published", "updated") if cr.is_month_or_date(s[k])]
        if any(cr.date_range(d)[0] > doc["as_of"] for d in dates):
            bad.append(f"source {sid}: dated after as_of {doc['as_of']}")
        if len(dates) == 2 and cr.date_range(dates[1])[1] < cr.date_range(dates[0])[0]:
            bad.append(f"source {sid}: updated {dates[1]} is before published {dates[0]}")
    seen_urls = {}
    for sid, s in good_sources.items():
        if isinstance(s["url"], str):
            u = same_address(s["url"])
            if u in seen_urls:
                bad.append(f"source {sid}: same address as source {seen_urls[u]}; one source per publication")
            seen_urls.setdefault(u, sid)
    recs = doc["records"]
    ids = [r.get("id") if isinstance(r, dict) else None for r in recs]
    used = {}
    for n, r in enumerate(recs):
        if not isinstance(r, dict):
            bad.append(f"record {n + 1}: must be a JSON object")
            continue
        i = r["id"] if cr.text(r.get("id")) else f"record {n + 1}"
        if r.get("id") is not None and ids.count(r["id"]) > 1 and ids.index(r["id"]) == n:  # before the shape check, so a malformed copy can't hide it
            bad.append(f"{i}: this ID is used {ids.count(r['id'])} times")
        if list(r) != FIELDS:
            missing, extra = set(FIELDS) - set(r), set(r) - set(FIELDS)
            bad.append(f"{i}: fields differ from the schema (missing {sorted(missing)}, extra {sorted(extra)}, or out of order)")
            continue
        if not isinstance(r["id"], str) or not re.fullmatch(r"[a-z0-9]+(?:[.-][a-z0-9]+)*", r["id"]):
            bad.append(f"{i}: IDs are lower-case words joined by '-' or '.'")
        if not cr.text(r["publisher"]):
            bad.append(f"{i}: publisher must be non-empty text")
        if not functions_ok(r["functions"]):
            bad.append(f"{i}: functions must be a non-empty list of distinct values from {list(FUNCTIONS)}")
        if not isinstance(r["coverage"], str) or r["coverage"] not in COVERAGE:
            bad.append(f"{i}: coverage must be one of {sorted(COVERAGE)}")
        elif r["coverage"] == "plans_only" and (r["capabilities"] or r["advice"]):
            bad.append(f"{i}: coverage is plans_only, so capabilities and advice must be empty; use 'full' once they are taken")
        src = None
        if not isinstance(r["source"], str) or r["source"] not in sources:
            bad.append(f"{i}: source {r['source']!r} is not defined")
        else:
            src = good_sources.get(r["source"])  # None if the source itself is malformed (reported above)
            if r["source"] in used:
                bad.append(f"{i}: source {r['source']} is already used by {used[r['source']]}; one record per publication")
            used.setdefault(r["source"], r["id"])
        for k, keys in ITEM_FIELDS.items():
            items = r[k]
            if not isinstance(items, list):
                bad.append(f"{i}: {k} must be a list")
                continue
            for m, it in enumerate(items, 1):
                at = f"{i}: {k} {m}"
                if not isinstance(it, dict) or list(it) != keys:
                    bad.append(f"{at}: must have exactly {keys}, in that order")
                    continue
                words(f"{at} text", it["text"], bad)
                if "by" in it and it["by"] is not None and not is_by(it["by"]):
                    bad.append(f"{at}: by must be YYYY, YYYY-Qn, YYYY-Hn, YYYY-MM or YYYY-MM-DD, or null")
                if k == "advice" and (not isinstance(it["audience"], str) or it["audience"] not in AUDIENCES):
                    bad.append(f"{at}: audience {it['audience']!r} is not one of {sorted(AUDIENCES)}")
                if k == "plans" and it["timeline_id"] is not None:
                    check_plan_link(at, it, src, links, bad)
                if k == "capabilities" and it["readiness_id"] is not None and (
                        not isinstance(it["readiness_id"], str) or it["readiness_id"] not in links["readiness"]):
                    bad.append(f"{at}: readiness_id {it['readiness_id']!r} is not a record in readiness.json")
        if all(isinstance(r[k], list) and not r[k] for k in ITEM_FIELDS):
            bad.append(f"{i}: records nothing; give at least one plan, capability or piece of advice")
        if not cr.is_date(r["reviewed_on"]):
            bad.append(f"{i}: reviewed_on must be YYYY-MM-DD")
        elif r["reviewed_on"] > doc["as_of"]:
            bad.append(f"{i}: reviewed_on {r['reviewed_on']} is after as_of {doc['as_of']}")
        elif src and cr.is_month_or_date(src.get("published")) and r["reviewed_on"] < cr.date_range(src["published"])[0]:
            bad.append(f"{i}: reviewed_on {r['reviewed_on']} is before its source was published")
        elif src and cr.is_month_or_date(src.get("updated")) and r["reviewed_on"] < cr.date_range(src["updated"])[0]:
            bad.append(f"{i}: reviewed_on {r['reviewed_on']} is before its source's last update ({src['updated']}); check the record against the current text")
        if r["revision_status"] not in ("current", "superseded"):
            bad.append(f"{i}: revision_status must be 'current' or 'superseded'")
        if r["supersedes"] is not None and (not isinstance(r["supersedes"], str) or r["supersedes"] not in ids or r["supersedes"] == r["id"]):
            bad.append(f"{i}: supersedes {r['supersedes']!r}, which is not another record")
    swept = set()
    for n, w in enumerate(doc["sweeps"], 1):
        at = f"sweep {n}"
        if not isinstance(w, dict) or list(w) != SWEEP_FIELDS:
            bad.append(f"{at}: must have exactly {SWEEP_FIELDS}, in that order")
            continue
        if not isinstance(w["function"], str) or w["function"] not in FUNCTIONS:
            bad.append(f"{at}: function must be one of {list(FUNCTIONS)}")
        elif w["function"] in swept:
            bad.append(f"{at}: {w['function']} is listed as swept twice")
        else:
            swept.add(w["function"])
        if not cr.is_date(w["completed_on"]):
            bad.append(f"{at}: completed_on must be YYYY-MM-DD")
        elif w["completed_on"] > doc["as_of"]:
            bad.append(f"{at}: completed_on {w['completed_on']} is after as_of {doc['as_of']}")
        words(f"{at} note", w["note"], bad)  # which vendors the sweep covered, and where its searches are logged
        verdict = GAP_VERDICT.search(w["note"].replace("\u2019", "'")) if cr.text(w["note"]) else None
        if verdict:
            bad.append(f"{at} note: {verdict.group(0)!r} judges a vendor; a sweep note only says what was searched")
    fold = lambda x: name_key(x) if isinstance(x, str) else None
    subjects = [fold(g.get("subject")) if isinstance(g, dict) else None for g in doc["gaps"]]  # one slot per gap, so positions line up
    publishers = {fold(r.get("publisher")) for r in recs if isinstance(r, dict)}
    for src in sources.values():  # bylines too, inside and outside a parenthesis: "Google (Chrome Security Team)"
        if isinstance(src, dict) and isinstance(src.get("publisher"), str):
            publishers |= {fold(src["publisher"])} | {fold(part.strip()) for part in re.split(r"[()]", src["publisher"]) if part.strip()}
    for n, g in enumerate(doc["gaps"], 1):
        at = f"gap {n}"
        key = subjects[n - 1]
        if key is not None and subjects.count(key) > 1 and subjects.index(key) == n - 1:
            bad.append(f"{at}: subject {g['subject']!r} is listed {subjects.count(key)} times")
        if key is not None and key in publishers:
            bad.append(f"{at}: {g['subject']!r} has recorded statements, so it is not a gap")
        if not isinstance(g, dict) or list(g) != GAP_FIELDS:
            bad.append(f"{at}: must have exactly {GAP_FIELDS}, in that order")
            continue
        if not functions_ok(g["functions"]):
            bad.append(f"{at}: functions must be a non-empty list of distinct values from {list(FUNCTIONS)}")
        else:
            for f in g["functions"]:
                if f not in swept:
                    bad.append(f"{at}: {f} has not been swept; a gap is listed only after its function's sweep is recorded in sweeps")
        if not cr.is_date(g["searched_on"]):
            bad.append(f"{at}: searched_on must be YYYY-MM-DD")
        elif g["searched_on"] > doc["as_of"]:
            bad.append(f"{at}: searched_on {g['searched_on']} is after as_of {doc['as_of']}")
        if not cr.text(g["subject"]):  # a name is taken as written: the word lists apply to our note, not to it
            bad.append(f"{at} subject must be non-empty text")
        words(f"{at} note", g["note"], bad)  # the note says what was searched for and what was found
        verdict = GAP_VERDICT.search(g["note"].replace("\u2019", "'")) if cr.text(g["note"]) else None
        if verdict:
            bad.append(f"{at} note: {verdict.group(0)!r} judges the vendor; a gap only says what our search found")
    if bad:
        return bad
    by_id = {r["id"]: r for r in recs}
    replaced = {}
    for r in recs:
        if r["supersedes"]:
            old = by_id[r["supersedes"]]
            if old["publisher"] != r["publisher"]:
                bad.append(f"{r['id']}: supersedes {old['id']}, which has a different publisher")
            if old["id"] in replaced:
                bad.append(f"{old['id']}: superseded by both {replaced[old['id']]} and {r['id']}")
            replaced[old["id"]] = r["id"]
            new_date, old_date = sources[r["source"]]["published"], sources[old["source"]]["published"]
            if new_date and old_date and cr.date_range(new_date)[1] < cr.date_range(old_date)[0]:
                bad.append(f"{r['id']}: supersedes {old['id']}, which was published later")
    for r in recs:
        if (r["id"] in replaced) != (r["revision_status"] == "superseded"):
            bad.append(f"{r['id']}: revision_status is 'superseded' exactly when a later record supersedes it")
        seen, cur = set(), r
        while cur["supersedes"]:
            if cur["id"] in seen:
                bad.append(f"{r['id']}: its supersedes chain loops")
                break
            seen.add(cur["id"])
            cur = by_id[cur["supersedes"]]
    bad += [f"source {s}: defined but not used" for s in sorted(set(sources) - set(used))]
    return bad


def name_key(name):
    """Sort and compare names by their letters, accents and case aside, so "Exámple" matches "Example" and an accented initial isn't pushed after Z."""
    return "".join(ch for ch in unicodedata.normalize("NFKD", name) if not unicodedata.combining(ch)).casefold()


def coverage_sentence(doc):
    """Which functions have been fully searched, from the sweeps list, so the page can't claim more than the data records."""
    done = [FUNCTIONS[f] for f in FUNCTIONS if f in {w["function"] for w in doc["sweeps"]}]
    absent = "a vendor's absence from a table says nothing about whether it has published a statement or has a plan."
    if not done:
        return "No function has been fully searched yet, so " + absent
    listed = " (searches that found nothing are listed at the end)" if doc["gaps"] else ""
    return f"Fully searched so far: {'; '.join(done)}{listed}. Elsewhere, " + absent


def plural(n, word):
    return f"{n} {word}" + ("" if n == 1 else "s")


def prose(s):
    """Free text for the index, on one line, with Markdown and HTML characters neutralised, so '*.example.com' can't turn into italics."""
    out = cr.cell(s)  # cell() escapes backslashes before pipes, so text can't escape the escaping
    for ch in "*_`[]~":
        out = out.replace(ch, "\\" + ch)
    return out.replace("<", "&lt;")


def items(r, k):
    """One cell: each item on its own line, its date first so the date can't seem to belong to a trailing clause."""
    out = []
    for it in r[k]:
        when = f"**{cr.cell(it['by'])}:** " if it.get("by") else ""
        if k == "plans":
            out.append(when + prose(it["text"]) + (f" · `{cr.cell(it['timeline_id'])}`" if it["timeline_id"] else ""))
        elif k == "capabilities":
            out.append(prose(it["text"]) + (f" · `{cr.cell(it['readiness_id'])}`" if it["readiness_id"] else ""))
        else:
            out.append(when + prose(it["text"]) + f" *({it['audience'].replace('_', ' ')})*")
    if out:
        return "<br>".join(out)
    return "None in this statement" if r["coverage"] == "full" else "—"


def statement(doc, r, full=True):
    """The statement cell. A pointer row (full=False) carries only the link and dates, so a vendor with more functions doesn't get more notes."""
    s = doc["sources"][r["source"]]
    date = s["published"] or "date not established"
    if s["updated"]:
        date += f", updated {s['updated']}"
    note = f" *{prose(s['date_note'])}*" if full and s.get("date_note") else ""
    cov = f"<br>*{COVERAGE[r['coverage']]}*" if full and COVERAGE[r["coverage"]] else ""
    return f"[{prose(s['label'])}]({cr.link(s['url'])}) ({date}){note}{cov}"


def home(r):
    """The function whose table carries a record's full row: the first of its functions in page order, so no author choice is involved."""
    return min(r["functions"], key=list(FUNCTIONS).index)


def anchor(title):
    """GitHub's heading anchor: lower case, spaces to hyphens, other punctuation dropped."""
    return re.sub(r"[^a-z0-9 -]", "", title.lower()).replace(" ", "-")


def render(doc):
    current = [r for r in doc["records"] if r["revision_status"] == "current"]
    out = [BEGIN, f"*Generated from [statements.json](statements.json) by `check_statements.py`, as of {doc['as_of']}: "
                  f"{plural(len(doc['records']), 'statement')} ({len(current)} current), {plural(len(doc['gaps']), 'recorded gap')}. Edit the JSON, not this page.*", "",
           "Each row is one publication. Everything in its content columns is what the publisher says, not a finding by this project. "
           "Plans are what the publisher says it will do or require. Roadmap targets are stated intentions, and many statements say they may change and are not commitments; "
           "the register reads every roadmap target that way. A root program's requirements apply as the program writes them. "
           "Shipped capabilities are as the statement describes them on its date. " + P256_NOTE + " "
           "\"None in this statement\" means the statement was read for that column and has nothing of that kind; "
           "a dash means the column has not been taken from the statement yet, which says nothing about the statement. "
           "Within each function, publishers are in alphabetical order; within a cell, items follow the order of the source. "
           "A statement appears only under the functions in which it names a product or service: in full under the first of them on this page and as a pointer under the others. "
           "Each publisher's other statements are in the list by date. The order of the functions is editorial, roughly where trust starts, not a ranking. "
           "The register is selective and grows over time. " + coverage_sentence(doc) + " "
           "Searches are logged on [issue #184](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/184).", ""]
    for key, title in FUNCTIONS.items():
        rows = sorted((r for r in current if key in r["functions"]), key=lambda r: (name_key(r["publisher"]), r["id"]))
        if not rows:
            continue
        out += [f"## {title}", ""]
        out += ["| Publisher | Statement | Plans, per the publisher | Shipped, per the publisher | Advice, per the publisher |",
                "| --- | --- | --- | --- | --- |"]
        for r in rows:
            first = home(r)
            if first == key:  # the full row appears once, under the first of the record's functions in page order
                out.append("| " + " | ".join((prose(r["publisher"]), statement(doc, r), items(r, "plans"), items(r, "capabilities"), items(r, "advice"))) + " |")
            else:  # elsewhere a pointer, so a vendor with more functions doesn't get more space
                out.append(f"| {prose(r['publisher'])} | {statement(doc, r, full=False)} | Full entry under [{FUNCTIONS[first]}](#{anchor(FUNCTIONS[first])}) | | |")
        out.append("")
    out += ["## All statements by date", "",
            "Newest first; statements published the same day are in alphabetical order. Superseded statements stay listed, so a changed plan keeps its history.", ""]
    replaced = {r["supersedes"]: r["id"] for r in doc["records"] if r["supersedes"]}
    alpha = sorted(doc["records"], key=lambda r: (name_key(r["publisher"]), r["id"]))
    def newest(r):  # a month-only date sorts by its last day, so it isn't pushed below every day in that month
        p = doc["sources"][r["source"]]["published"]
        return cr.date_range(p)[1] if p else ""
    for r in sorted(alpha, key=newest, reverse=True):  # stable: ties stay alphabetical
        s = doc["sources"][r["source"]]
        note = f" *(superseded by `{replaced[r['id']]}`)*" if r["id"] in replaced else ""
        out.append(f"- {s['published'] or 'undated'} · {prose(r['publisher'])} · [{prose(s['label'])}]({cr.link(s['url'])}) · `{r['id']}`{note}")
    if doc["gaps"]:
        out += ["", "## Not found in this pass", "",
                "We searched for a public, primary-source statement of the post-quantum plans, shipped capabilities or advice of each of these organizations or products, "
                "and did not find one. That is a fact about our search on that date, not about the organization's plans. Corrections with a source are welcome.", ""]
        for g in sorted(doc["gaps"], key=lambda g: name_key(g["subject"])):
            fn = "; ".join(FUNCTIONS[x] for x in FUNCTIONS if x in g["functions"])  # page order, as in the tables
            out.append(f"- {prose(g['subject'])} ({fn}), searched {g['searched_on']}" + f": {prose(g['note'])}")
    return "\n".join(out + [END])


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="backslashreplace")
    try:
        doc = json.loads(DATA.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, ValueError, RecursionError) as e:
        print(f"statements.json cannot be read as JSON: {e}")
        return 1
    bad = problems(doc)
    if not bad:  # an index built from broken records would mislead
        try:
            page = INDEX.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as e:
            page = None
            bad.append(f"index.md: cannot be read: {e}")
        if page is not None:
            if page.count(BEGIN) != 1 or page.count(END) != 1 or page.index(BEGIN) > page.index(END):
                bad.append(f"index.md: needs exactly one {BEGIN} ... {END} block, in that order")
            else:
                new = re.sub(re.escape(BEGIN) + r".*?" + re.escape(END), lambda m: render(doc), page, flags=re.S)
                if new != page:
                    if "--write" in argv:
                        INDEX.write_text(new, encoding="utf-8")
                        print("index.md: rewritten")
                    else:
                        bad.append("index.md: out of date; run with --write")
    recs = doc.get("records") if isinstance(doc, dict) and isinstance(doc.get("records"), list) else []
    gaps = doc.get("gaps") if isinstance(doc, dict) and isinstance(doc.get("gaps"), list) else []
    print(f"{len(recs)} statements, {len(gaps)} gaps, {len(bad)} problems")
    for b in bad:
        print("  " + b)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
