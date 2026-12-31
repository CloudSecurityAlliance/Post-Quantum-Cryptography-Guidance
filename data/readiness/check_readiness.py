#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Check readiness.json, and keep the generated views (the tables and the per-vendor timelines) in step with it.

Usage: python3 data/readiness/check_readiness.py [--write]
Without --write it reports problems and whether a view is out of date. With --write it also rewrites the views.
Standard library only, no network. Exit code 1 means something needs fixing.
It checks shape and consistency, not whether a source says what a record claims. A reader has to do that.
"""
import datetime, json, pathlib, re, sys, urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE / "readiness.json"
VIEWS = {"operating-systems.md": lambda doc: table(doc, "operating_system"),
         "hardware.md": lambda doc: table(doc, "hardware"),
         "libraries.md": lambda doc: table(doc, "library"),
         "applications.md": lambda doc: table(doc, "application"),
         "timelines.md": lambda doc: timelines(doc),
         "summary.md": lambda doc: summary(doc)}
BEGIN, END = "<!-- BEGIN GENERATED: check_readiness.py -->", "<!-- END GENERATED -->"

ENUMS = {
    "category": {"operating_system", "library", "hardware", "service", "application", "appliance"},
    "function": {"key_establishment", "signature", "not_stated"},
    "stack_depth": {"primitive", "algorithm", "platform_api", "protocol", "format", "pki", "not_stated"},
    "documented_state": {"planned", "preview", "available", "opt_in", "default", "required", "retired", "not_supported", "unknown"},
    "execution_layer": {"L0", "L1", "L2", "L3", "L4", "unknown"},
    "key_protection": {"hardware_backed", "software", "unknown", "not_applicable"},
    "evidence_type": {"vendor_statement", "package_evidence", "component_version_inference", "secondary_report", "independent_test", "local_test"},
    "revision_status": {"current", "superseded"},
}
TEXT_OR_NULL = ["patch", "interface", "protocol", "validation", "conditions", "limitations", "conflicts", "supersedes"]
REQUIRED_TEXT = ["id", "vendor", "product", "release"]
DATE_BASIS = {"release", "announcement", "validation", "retrospective", "document"}
FIELDS = ["id", "category", "vendor", "product", "release", "patch", "available_from", "date_basis", "function", "stack_depth", "interface", "protocol",
          "algorithms", "mechanisms", "hybrid", "documented_state", "observed", "execution_layer", "key_protection",
          "validation", "conditions", "limitations", "conflicts", "evidence_type", "sources", "reviewed_on",
          "revision_status", "supersedes"]
OBSERVED = ["state", "method", "date", "environment"]
TESTED = {"independent_test", "local_test"}
SOURCE_REQUIRED = ["publisher", "label", "url", "published", "updated"]
SOURCE_OPTIONAL = ["date_note"]
LABEL = {"key_establishment": "Key establishment", "signature": "Signature", "not_stated": "Not stated",
         "platform_api": "platform API", "pki": "PKI", "opt_in": "opt-in", "not_supported": "not supported"}


def is_date(s):
    """A full calendar date, YYYY-MM-DD."""
    if not isinstance(s, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", s):
        return False
    try:
        datetime.date.fromisoformat(s)
        return True
    except ValueError:
        return False


def is_month_or_date(s):
    if is_date(s):
        return True
    if not isinstance(s, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}", s):
        return False
    try:
        datetime.date(int(s[:4]), int(s[5:]), 1)
        return True
    except ValueError:
        return False


def is_partial_date(s):
    """YYYY, YYYY-MM or YYYY-MM-DD, each a real calendar value."""
    return is_month_or_date(s) or (isinstance(s, str) and re.fullmatch(r"[0-9]{4}", s) is not None and int(s) >= 1)


def date_range(s):
    """First and last full date a YYYY, YYYY-MM or YYYY-MM-DD value could mean."""
    if len(s) == 4:
        return f"{s}-01-01", f"{s}-12-31"
    if len(s) == 7:
        y, m = int(s[:4]), int(s[5:])
        last = 31 if m == 12 else (datetime.date(y, m + 1, 1) - datetime.timedelta(days=1)).day
        return f"{s}-01", f"{s}-{last:02d}"
    return s, s


def is_https_url(s):
    """https, a real host name (dotted labels of letters, digits and inner hyphens), optional port, path and query."""
    try:
        u = urllib.parse.urlsplit(s)
        u.port  # raises on a malformed port
    except (TypeError, ValueError, AttributeError):
        return False
    labels = (u.hostname or "").split(".")
    return (u.scheme == "https" and len(labels) >= 2 and re.fullmatch(r"[a-z]{2,}", labels[-1]) is not None
            and all(re.fullmatch(r"[a-z0-9](?:[a-z0-9-]*[a-z0-9])?", x) for x in labels) and not re.search(r"\s", s))


def text(x):
    return isinstance(x, str) and x.strip() != ""


def problems(doc):
    """Everything wrong with the document. Types are checked before values, so malformed input is reported, not crashed on."""
    if not isinstance(doc, dict):
        return ["top level: must be a JSON object"]
    bad = [f"top level: '{k}' must be {kind}" for k, ok, kind in (
        ("schema_version", text, "non-empty text"), ("as_of", is_date, "a YYYY-MM-DD date"),
        ("status", text, "non-empty text"), ("description", text, "non-empty text"),
        ("sources", lambda x: isinstance(x, dict), "an object"), ("records", lambda x: isinstance(x, list), "a list"))
        if not ok(doc.get(k))]
    if bad:
        return bad
    sources, recs = doc["sources"], doc["records"]
    lines = doc.get("release_lines", {})
    if not isinstance(lines, dict) or not all(text(v) for v in lines.values()):
        return ["top level: 'release_lines' must map product names to non-empty text"]
    named = {r.get("product") for r in recs if isinstance(r, dict) and r.get("category") in ("application", "library") and text(r.get("product"))}
    bad += [f"release_lines: no application or library record for {k!r}" for k in lines if k not in named]
    for sid, s in sources.items():
        if not isinstance(s, dict) or not set(SOURCE_REQUIRED) <= set(s) or not set(s) <= set(SOURCE_REQUIRED + SOURCE_OPTIONAL):
            bad.append(f"source {sid}: needs exactly {SOURCE_REQUIRED}, optionally {SOURCE_OPTIONAL}")
            continue
        bad += [f"source {sid}: {k} must be non-empty text" for k in ("publisher", "label") if not text(s[k])]
        if not is_https_url(s["url"]):
            bad.append(f"source {sid}: url must be a full https address")
        bad += [f"source {sid}: {k} must be YYYY-MM or YYYY-MM-DD, or null" for k in ("published", "updated")
                if s[k] is not None and not is_month_or_date(s[k])]
        if "date_note" in s and not text(s["date_note"]):
            bad.append(f"source {sid}: date_note must be non-empty text when present")
    ids = [r.get("id") if isinstance(r, dict) else None for r in recs]
    used = set()
    for n, r in enumerate(recs):
        if not isinstance(r, dict):
            bad.append(f"record {n + 1}: must be a JSON object")
            continue
        i = r["id"] if text(r.get("id")) else f"record {n + 1}"
        if list(r) != FIELDS:
            missing, extra = set(FIELDS) - set(r), set(r) - set(FIELDS)
            bad.append(f"{i}: fields differ from the schema (missing {sorted(missing)}, extra {sorted(extra)}, or out of order)")
            continue
        if ids.count(r["id"]) > 1 and ids.index(r["id"]) == n:
            bad.append(f"{i}: this ID is used {ids.count(r['id'])} times")
        if not isinstance(r["id"], str) or not re.fullmatch(r"[a-z0-9]+(?:[.-][a-z0-9]+)*", r["id"]):
            bad.append(f"{i}: IDs are lower-case words joined by '-' or '.'")
        for k, allowed in ENUMS.items():
            if not isinstance(r[k], str) or r[k] not in allowed:
                bad.append(f"{i}: {k} {r[k]!r} is not one of {sorted(allowed)}")
        bad += [f"{i}: {k} must be non-empty text" for k in REQUIRED_TEXT if not text(r[k])]
        bad += [f"{i}: {k} must be non-empty text or null" for k in TEXT_OR_NULL if r[k] is not None and not text(r[k])]
        for k in ("algorithms", "mechanisms"):
            if not isinstance(r[k], list) or not all(text(x) for x in r[k]):
                bad.append(f"{i}: {k} must be a list of names (empty means not stated)")
        if r["available_from"] is not None and not is_partial_date(r["available_from"]):
            bad.append(f"{i}: available_from must be YYYY, YYYY-MM or YYYY-MM-DD, or null")
        if r["date_basis"] is not None and (not isinstance(r["date_basis"], str) or r["date_basis"] not in DATE_BASIS):
            bad.append(f"{i}: date_basis {r['date_basis']!r} is not one of {sorted(DATE_BASIS)}, or null")
        if (r["available_from"] is None) != (r["date_basis"] is None):
            bad.append(f"{i}: available_from and date_basis go together: both set or both null")
        if is_partial_date(r["available_from"]) and is_date(doc.get("as_of")) and date_range(r["available_from"])[0] > doc["as_of"]:
            bad.append(f"{i}: available_from {r['available_from']} is after as_of {doc['as_of']}; a planned date belongs in conditions")
        if r["evidence_type"] == "secondary_report" and r["documented_state"] != "unknown":
            bad.append(f"{i}: a secondary_report record must have documented_state unknown")
        if r["hybrid"] is not None and type(r["hybrid"]) is not bool:
            bad.append(f"{i}: hybrid must be true, false or null")
        o = r["observed"]
        if o is not None and not (isinstance(o, dict) and sorted(o) == sorted(OBSERVED) and isinstance(o["state"], str) and o["state"] in ENUMS["documented_state"]
                                  and is_date(o["date"]) and text(o["method"]) and text(o["environment"])):
            bad.append(f"{i}: observed must be null or {{{', '.join(OBSERVED)}}} with a known state, a YYYY-MM-DD date, "
                       "and the method and environment described")
        if isinstance(r["evidence_type"], str) and (r["evidence_type"] in TESTED) != (o is not None):
            bad.append(f"{i}: an 'observed' entry goes with evidence_type {sorted(TESTED)}, and only with those")
        if not is_date(r["reviewed_on"]):
            bad.append(f"{i}: reviewed_on must be YYYY-MM-DD")
        if not isinstance(r["sources"], list) or not r["sources"]:
            bad.append(f"{i}: sources must be a non-empty list")
        else:
            for s in r["sources"]:
                if not isinstance(s, dict) or sorted(s) != ["id", "location"] or not (s["location"] is None or text(s["location"])):
                    bad.append(f"{i}: each source is {{id, location}}, with location text or null")
                elif not isinstance(s["id"], str) or s["id"] not in sources:
                    bad.append(f"{i}: source {s['id']!r} is not defined")
                else:
                    used.add(s["id"])
        if r["supersedes"] == r["id"]:
            bad.append(f"{i}: a record cannot supersede itself")
        elif r["supersedes"] is not None and r["supersedes"] not in ids:
            bad.append(f"{i}: supersedes {r['supersedes']!r}, which does not exist")
    if "not_tested" in doc["status"] and any(isinstance(r, dict) and r.get("observed") for r in recs):
        bad.append("top level: status says not tested, but a record has an observation; update the status")
    if bad:
        return bad
    by_id = {r["id"]: r for r in recs}
    replaced = {r["supersedes"] for r in recs if r["supersedes"]}
    for r in recs:
        if r["id"] in replaced and r["revision_status"] != "superseded":
            bad.append(f"{r['id']}: a later record supersedes it, so its revision_status must be 'superseded'")
        if r["revision_status"] == "superseded" and r["id"] not in replaced:
            bad.append(f"{r['id']}: marked superseded, but no record supersedes it")
        seen, cur = set(), r
        while cur["supersedes"]:
            if cur["id"] in seen:
                bad.append(f"{r['id']}: its supersedes chain loops")
                break
            seen.add(cur["id"])
            cur = by_id[cur["supersedes"]]
    bad += [f"source {s}: defined but not used" for s in sorted(set(sources) - used)]
    return bad


def link(url):
    """A link destination that Markdown cannot cut short: angle brackets allow parentheses unchanged."""
    return "<" + url.replace("<", "%3C").replace(">", "%3E") + ">"


def cell(s):
    return " ".join(str(s).replace("\\", "\\\\").replace("|", "\\|").split())


def mechanism(r):
    if r["mechanisms"]:
        out = ", ".join(r["mechanisms"])
    elif r["algorithms"]:
        out = ", ".join(r["algorithms"]) + " (parameters not stated)"
    else:
        out = "not stated"
    if r["hybrid"] is True:
        out += " · hybrid"
    elif r["hybrid"] is False:
        out += " · pure PQC, not hybrid"
    return out


def where(r):
    parts = [p for p in (r["protocol"], r["interface"]) if p]
    return " via ".join(parts) if len(parts) == 2 else (parts[0] if parts else "not stated")


def since(r):
    return f"{r['available_from']} ({r['date_basis']})" if r["available_from"] else "not dated"


def product(r):
    p, v = r["product"], r["vendor"]
    return p if p.startswith(v) or v.startswith(p) else f"{v} {p}"


ASPECT = {"primitive": "Math primitives", "algorithm": "Full algorithm", "platform_api": "Platform API",
          "protocol": "Protocol", "format": "Signed formats", "pki": "PKI", "not_stated": "PQC, depth not stated"}
SUPPORTING = {"preview", "available", "opt_in", "default", "required"}


def aspect(r):
    """The timeline groups records by aspect. A vendor's library is its SDK, whatever the depth."""
    if r["category"] == "library":
        return "SDK or library"
    if r["category"] == "hardware" and r["stack_depth"] == "format":
        return "Firmware or boot signing"
    where_ = {"hardware": " (hardware)", "operating_system": " (OS)"}.get(r["category"], "")
    return ASPECT[r["stack_depth"]] + where_


def state_label(r):
    s = LABEL.get(r["documented_state"], r["documented_state"])
    return "superseded: " + s if r["revision_status"] == "superseded" else s


def firsts(recs):
    """Per aspect, the current supporting records that could be the earliest, given each date's precision.

    A year-only date could fall anywhere in that year, so a record dated 2023 and one dated 2023-01-01 are both
    candidates. Returns {record id: number of candidates for its aspect}."""
    out, by_aspect = {}, {}
    for r in recs:
        # A library's aspect comes from its category, so only a non-library record with no stated depth lacks one.
        no_aspect = r["stack_depth"] == "not_stated" and r["category"] != "library"
        if r["documented_state"] in SUPPORTING and r["revision_status"] == "current" and not no_aspect:
            by_aspect.setdefault(aspect(r), []).append(r)
    for group in by_aspect.values():
        earliest_end = min(date_range(r["available_from"])[1] for r in group)
        cands = [r for r in group if date_range(r["available_from"])[0] <= earliest_end]
        out.update({r["id"]: len(cands) for r in cands})
    return out


def timelines(doc):
    """One section per vendor: dated records in date order, marking the first supporting record of each aspect."""
    out = [BEGIN, f"*Generated from [readiness.json](readiness.json) by `check_readiness.py`, as of {doc['as_of']}. "
                  "Edit the JSON, not this page.*", ""]
    vendors = sorted({r["vendor"] for r in doc["records"]}, key=str.lower)
    undated = []
    for v in vendors:
        recs = sorted((r for r in doc["records"] if r["vendor"] == v and r["available_from"]),
                      key=lambda r: (r["available_from"], r["id"]))
        undated += [r for r in doc["records"] if r["vendor"] == v and not r["available_from"]]
        if not recs:
            continue
        first = firsts(recs)
        out += [f"### {cell(v)}", "", "| Date | Date is | Aspect | Product and release | Function | Algorithms | Layer | Documented state | Record |",
                "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
        for r in recs:
            a = aspect(r)
            n = first.get(r["id"])
            a = a if not n else f"**{a}** (first)" if n == 1 else f"**{a}** (one of {n} possible firsts; same date, or dates too coarse to order)"
            out.append("| " + " | ".join(cell(x) for x in (
                r["available_from"], r["date_basis"], a, f"{product(r)} {r['release']}",
                LABEL[r["function"]], ", ".join(r["mechanisms"] or r["algorithms"]) or "not stated",
                r["execution_layer"], state_label(r), f"`{r['id']}`")) + " |")
        out.append("")
    if undated:
        by_vendor = {}
        for r in undated:
            by_vendor.setdefault(r["vendor"], []).append(r["id"])
        out += ["### Not yet dated", "", f"{len(undated)} records have no `available_from` yet, so they are not placed on a timeline:", ""]
        out += [f"- {cell(v)}: " + ", ".join(f"`{i}`" for i in ids) for v, ids in sorted(by_vendor.items(), key=lambda kv: kv[0].lower())]
    while out[-1] == "":
        out.pop()
    return "\n".join(out + [END])


SUMMARY = (("operating_system", "Operating systems"), ("application", "Applications and servers"), ("library", "Libraries and runtimes"))
FAMILY = (("kyber", "Kyber (draft)"), ("sntrup", "Streamlined NTRU Prime"), ("mlkem", "ML-KEM"), ("mldsa", "ML-DSA"), ("slhdsa", "SLH-DSA"),
          ("lms", "LMS"), ("xmss", "XMSS"))
NOT_STANDARD = {"Kyber (draft)": "Kyber (draft; replaced by ML-KEM)", "Streamlined NTRU Prime": "Streamlined NTRU Prime (not a NIST standard)"}
UNNAMED = "not named"
CMVP = "https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/"


def family(mechanism):
    """The algorithm family of a parameter set or wire name, or None. Kyber and sntrup come first: hybrids name several things."""
    name = mechanism.lower().replace("-", "")
    return next((f for key, f in FAMILY if key in name), None)


def reach(r):
    """In a protocol (and which), or only there for software to call."""
    if r["stack_depth"] == "protocol":
        return r["protocol"] or "protocol not stated"
    return {"format": "signed formats", "pki": "certificates", "not_stated": "not stated"}.get(r["stack_depth"], "library or API")


def earliest(recs):
    """The dated records that could be the earliest, then undated ones, whose place is unknown."""
    dated = [r for r in recs if r["available_from"]]
    if not dated:
        return recs
    end = min(date_range(r["available_from"])[1] for r in dated)
    return [r for r in dated if date_range(r["available_from"])[0] <= end] + [r for r in recs if not r["available_from"]]


def releases(recs, fam):
    """Each release with its own state and methods, so an opt-in method can't be read as a default."""
    out, undated = [], "order unknown" if any(r["available_from"] for r in recs) else "not dated"
    for r in recs:
        methods = [m for m in r["mechanisms"] if family(m) in (fam, None)]
        out.append(f"{r['release']}{', ' + r['patch'] if r['patch'] else ''} ({r['available_from'] or undated}): {state_label(r)}" + (f", {', '.join(methods)}" if methods else ""))
    return "; ".join(dict.fromkeys(out))


def needs(recs):
    """The conditions, without the peer's part, which the page states once."""
    texts = [re.sub(r"The (peer|client|server) must support it\.", "", r["conditions"] or "").strip() for r in recs]
    if len(set(texts)) == 1:
        return texts[0]
    return " / ".join(f"{r['release']}, {state_label(r)}: {x or 'none recorded'}" for r, x in zip(recs, texts))


def source_links(recs, src):
    seen, out = {}, []
    for s in dict.fromkeys(s["id"] for r in recs for s in r["sources"]):
        name = src[s]["publisher"]
        seen[name] = seen.get(name, 0) + 1
        out.append(f"[{cell(name)}{' ' + str(seen[name]) if seen[name] > 1 else ''}]({link(src[s]['url'])})")
    return ", ".join(out)


def summary(doc):
    """One row per product, function, place in the stack and algorithm family, from the current records."""
    out = [BEGIN, f"*Generated from [readiness.json](readiness.json) by `check_readiness.py`, as of {doc['as_of']}. Edit the JSON, not this page.*", ""]
    for category, title in SUMMARY:
        recs = [r for r in doc["records"] if r["category"] == category and r["revision_status"] == "current"]
        groups, other = {}, []
        for r in recs:
            if r["documented_state"] not in SUPPORTING:
                other.append(r)
                continue
            for fam in r["algorithms"] or [UNNAMED]:
                groups.setdefault((r["product"], r["function"], reach(r), fam), []).append(r)
        lines = category != "operating_system"  # an operating system release is its own line and has its own record
        supported = {k[:3] for k, g in groups.items() if any(r["documented_state"] != "preview" for r in g)}
        out += [f"## {title}", "", "| Product | For | Where | Algorithm | Earliest recorded | On by default | Conditions | FIPS 140-3 certificates | Sources | Checked |" + (" Older releases |" if lines else ""),
                "|" + " --- |" * (11 if lines else 10)]
        for key, g in sorted(groups.items(), key=lambda kv: tuple(x.lower() for x in kv[0])):
            fam = key[3]
            ready = [r for r in g if r["documented_state"] != "preview"]
            if fam == UNNAMED and not ready and key[:3] in supported:
                continue  # an unnamed preview says nothing that the supported release's row doesn't
            first = earliest(ready or g)  # a preview must not hide a supported release
            on = [r for r in g if r["documented_state"] in ("default", "required")]
            on = earliest(on) if on else []
            shown = list({r["id"]: r for r in first + on}.values())
            certs = sorted({c for r in g for part in re.findall(r"CMVP certificates? ([\d, and]+)", r["validation"] or "") for c in re.findall(r"\d+", part)}, key=int)
            a, b = releases(first, fam), releases(on, fam)
            out.append("| " + " | ".join([
                cell(key[0]), LABEL[key[1]], cell(key[2]), cell(NOT_STANDARD.get(fam, fam)), cell(a), "none recorded" if not on else ("from that release" if any(r["available_from"] for r in first) else "in that release") if a == b else cell(b),
                cell(needs(shown)) or "none recorded", ", ".join(f"[{c}]({CMVP}{c})" for c in certs) or "none recorded", source_links(shown, doc["sources"]),
                min(r["reviewed_on"] for r in shown)] + ([cell(doc.get("release_lines", {}).get(key[0], "not checked"))] if lines else [])) + " |")
        out.append("")
        if other:
            out += ["Recorded as planned, not supported, retired or unknown:", ""]
            out += [f"- {cell(r['product'])} {cell(r['release'])}, {LABEL[r['function']].lower()}, {cell(reach(r))}, "
                    f"{cell(', '.join(NOT_STANDARD.get(x, x) for x in r['algorithms']) or 'algorithm not named')}: {state_label(r)}."
                    + "".join(f" {cell(x)}" for x in (needs([r]), r["limitations"] if r["documented_state"] == "unknown" else None) if x)
                    + f" Sources: {source_links([r], doc['sources'])}"
                    for r in sorted(other, key=lambda r: (r["product"].lower(), r["id"]))]
            out.append("")
    while out[-1] == "":
        out.pop()
    return "\n".join(out + [END])


def table(doc, category):
    src = doc["sources"]
    rows = ["| Product | Release / patch | Since | Function | Stack depth | Where | Mechanism | Layer | Documented state | Sources, conditions and limits |",
            "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for r in doc["records"]:
        if r["category"] != category:
            continue
        release = r["release"] + (f"; {r['patch']}" if r["patch"] else "")
        state = LABEL.get(r["documented_state"], r["documented_state"])
        if r["observed"]:
            state += f"; observed {LABEL.get(r['observed']['state'], r['observed']['state'])} ({r['observed']['date']})"
        else:
            state += "; not tested"
        if r["revision_status"] == "superseded":
            state = "superseded: " + state
        links = "; ".join(f"[{src[s['id']]['label']}]({link(src[s['id']]['url'])})" + (f" ({s['location']})" if s["location"] else "")
                          for s in r["sources"])
        notes = [links]
        if r["evidence_type"] != "vendor_statement":
            notes.append(f"Evidence: {r['evidence_type'].replace('_', ' ')}.")
        notes += [x for x in (r["conditions"], r["limitations"]) if x]
        if r["validation"]:
            notes.append(f"Validation: {r['validation']}")
        if r["key_protection"] not in ("unknown", "not_applicable"):
            notes.append(f"Key protection: {r['key_protection'].replace('_', ' ')}.")
        if r["conflicts"]:
            notes.append(f"**Conflict:** {r['conflicts']}")
        rows.append("| " + " | ".join(cell(x) for x in (
            product(r), release, since(r),
            LABEL[r["function"]], LABEL.get(r["stack_depth"], r["stack_depth"]), where(r), mechanism(r), r["execution_layer"], state,
            " · ".join(notes))) + " |")
    n = len(rows) - 2
    lead = (f"*Generated from [readiness.json](readiness.json) by `check_readiness.py`: {n} records, as of {doc['as_of']}. "
            "Edit the JSON, not this table.*")
    return "\n".join([BEGIN, lead, "", *rows, END])


def main():
    if hasattr(sys.stdout, "reconfigure"):  # a malformed ID must not crash the report; StringIO has no reconfigure
        sys.stdout.reconfigure(errors="backslashreplace")
    try:
        doc = json.loads(DATA.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, ValueError, RecursionError) as e:  # ValueError: JSON errors, oversized integers
        print(f"readiness.json cannot be read as JSON: {e}")
        sys.exit(1)
    bad = problems(doc)
    if not bad:  # a table built from broken records would mislead
        for name, render in VIEWS.items():
            path = HERE / name
            try:
                page = path.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError) as e:
                bad.append(f"{name}: cannot be read: {e}")
                continue
            if page.count(BEGIN) != 1 or page.count(END) != 1 or page.index(BEGIN) > page.index(END):
                bad.append(f"{path.name}: needs exactly one {BEGIN} ... {END} block, in that order")
                continue
            new = re.sub(re.escape(BEGIN) + r".*?" + re.escape(END), lambda m: render(doc), page, flags=re.S)
            if new == page:
                continue
            if "--write" in sys.argv:
                path.write_text(new, encoding="utf-8")
                print(f"{path.name}: rewritten")
            else:
                bad.append(f"{path.name}: out of date; run with --write")
    recs = doc.get("records") if isinstance(doc, dict) and isinstance(doc.get("records"), list) else []
    counts = {}
    for r in recs:
        c = r.get("category") if isinstance(r, dict) and isinstance(r.get("category"), str) else "invalid"
        counts[c] = counts.get(c, 0) + 1
    nsrc = len(doc["sources"]) if isinstance(doc, dict) and isinstance(doc.get("sources"), dict) else 0
    print(f"{len(recs)} records ({', '.join(f'{k}: {v}' for k, v in sorted(counts.items(), key=str))}), {nsrc} sources, {len(bad)} problems")
    for b in bad:
        print("  " + b)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
