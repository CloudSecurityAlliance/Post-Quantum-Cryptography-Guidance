#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Check readiness.json, and keep the generated table in operating-systems.md in step with it.

Usage: python3 data/readiness/check_readiness.py [--write]
Without --write it reports problems and whether the table is out of date. With --write it also rewrites the table.
Standard library only, no network. Exit code 1 means something needs fixing.
It checks shape and consistency, not whether a source says what a record claims. A reader has to do that.
"""
import datetime, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE / "readiness.json"
VIEWS = {"operating_system": HERE / "operating-systems.md"}
BEGIN, END = "<!-- BEGIN GENERATED: check_readiness.py -->", "<!-- END GENERATED -->"

ENUMS = {
    "category": {"operating_system", "library", "hardware", "service", "application", "appliance"},
    "function": {"key_establishment", "signature", "not_stated"},
    "stack_depth": {"primitive", "algorithm", "platform_api", "protocol", "format", "pki"},
    "documented_state": {"planned", "preview", "available", "opt_in", "default", "required", "retired", "not_supported", "unknown"},
    "execution_layer": {"L0", "L1", "L2", "L3", "L4", "unknown"},
    "key_protection": {"hardware_backed", "software", "unknown", "not_applicable"},
    "evidence_type": {"vendor_statement", "package_evidence", "component_version_inference", "independent_test", "local_test"},
    "revision_status": {"current", "superseded"},
}
TEXT_OR_NULL = ["patch", "interface", "protocol", "validation", "conditions", "limitations", "conflicts", "supersedes"]
REQUIRED_TEXT = ["id", "vendor", "product", "release"]
FIELDS = ["id", "category", "vendor", "product", "release", "patch", "function", "stack_depth", "interface", "protocol",
          "algorithms", "mechanisms", "hybrid", "documented_state", "observed", "execution_layer", "key_protection",
          "validation", "conditions", "limitations", "conflicts", "evidence_type", "sources", "reviewed_on",
          "revision_status", "supersedes"]
OBSERVED = ["state", "method", "date", "environment"]
LABEL = {"key_establishment": "Key establishment", "signature": "Signature", "not_stated": "Not stated",
         "platform_api": "platform API", "pki": "PKI", "opt_in": "opt-in", "not_supported": "not supported"}


def is_date(s):
    try:
        datetime.date.fromisoformat(s)
        return True
    except (TypeError, ValueError):
        return False


def problems(doc):
    bad = []
    sources, recs = doc.get("sources", {}), doc.get("records", [])
    for k in ("schema_version", "as_of", "status", "description", "sources", "records"):
        if k not in doc:
            bad.append(f"top level: missing '{k}'")
    for sid, s in sources.items():
        if not str(s.get("url", "")).startswith("https://"):
            bad.append(f"source {sid}: needs an https url")
        for k in ("published", "updated"):
            if s.get(k) is not None and not re.fullmatch(r"\d{4}-\d\d(-\d\d)?", s[k]):
                bad.append(f"source {sid}: {k} must be YYYY-MM or YYYY-MM-DD, or null")
    ids = [r.get("id") for r in recs]
    used = set()
    for r in recs:
        i = r.get("id", "?")
        if list(r) != FIELDS:
            missing, extra = set(FIELDS) - set(r), set(r) - set(FIELDS)
            bad.append(f"{i}: fields differ from the schema (missing {sorted(missing)}, extra {sorted(extra)}, or out of order)")
            continue
        if ids.count(i) > 1 and ids.index(i) == recs.index(r):
            bad.append(f"{i}: this ID is used {ids.count(i)} times")
        if not re.fullmatch(r"[a-z0-9]+(?:[.-][a-z0-9]+)*", i):
            bad.append(f"{i}: IDs are lower-case words joined by '-' or '.'")
        for k, allowed in ENUMS.items():
            if r[k] not in allowed:
                bad.append(f"{i}: {k} '{r[k]}' is not one of {sorted(allowed)}")
        for k in REQUIRED_TEXT:
            if not isinstance(r[k], str) or not r[k].strip():
                bad.append(f"{i}: {k} must be non-empty text")
        for k in TEXT_OR_NULL:
            if r[k] is not None and (not isinstance(r[k], str) or not r[k].strip()):
                bad.append(f"{i}: {k} must be non-empty text or null")
        for k in ("algorithms", "mechanisms"):
            if not isinstance(r[k], list) or not all(isinstance(x, str) and x for x in r[k]):
                bad.append(f"{i}: {k} must be a list of names (empty means not stated)")
        if r["hybrid"] not in (True, False, None):
            bad.append(f"{i}: hybrid must be true, false or null")
        if r["observed"] is not None:
            o = r["observed"]
            if not isinstance(o, dict) or sorted(o) != sorted(OBSERVED) or o.get("state") not in ENUMS["documented_state"] or not is_date(o.get("date")):
                bad.append(f"{i}: observed must be null or {{{', '.join(OBSERVED)}}} with a known state and a YYYY-MM-DD date")
        if r["evidence_type"] in ("independent_test", "local_test") and r["observed"] is None:
            bad.append(f"{i}: a tested record needs an 'observed' entry")
        if not is_date(r["reviewed_on"]):
            bad.append(f"{i}: reviewed_on must be YYYY-MM-DD")
        if not r["sources"]:
            bad.append(f"{i}: needs at least one source")
        for s in r["sources"]:
            if not isinstance(s, dict) or sorted(s) != ["id", "location"]:
                bad.append(f"{i}: each source is {{id, location}}")
            elif s["id"] not in sources:
                bad.append(f"{i}: source '{s['id']}' is not defined")
            else:
                used.add(s["id"])
        if r["supersedes"] is not None and r["supersedes"] not in ids:
            bad.append(f"{i}: supersedes '{r['supersedes']}', which does not exist")
    replaced = {r["supersedes"] for r in recs if isinstance(r, dict) and r.get("supersedes")}
    for r in recs:
        if isinstance(r, dict) and r.get("id") in replaced and r.get("revision_status") != "superseded":
            bad.append(f"{r['id']}: a later record supersedes it, so its revision_status must be 'superseded'")
    bad += [f"source {s}: defined but not used" for s in sorted(set(sources) - used)]
    return bad


def cell(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def mechanism(r):
    named = r["mechanisms"] or r["algorithms"]
    text = ", ".join(named) if named else "not stated"
    if r["hybrid"] is True:
        text = "hybrid" if not named else f"hybrid {text}"
    elif r["hybrid"] is False and named:
        text += " (not hybrid)"
    return text


def where(r):
    parts = [p for p in (r["protocol"], r["interface"]) if p]
    return " via ".join(parts) if len(parts) == 2 else (parts[0] if parts else "not stated")


def table(doc, category):
    src = doc["sources"]
    rows = ["| Product | Release / patch | Function | Stack depth | Where | Mechanism | Documented state | Sources, conditions and limits |",
            "| --- | --- | --- | --- | --- | --- | --- | --- |"]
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
        links = "; ".join(f"[{src[s['id']]['label']}]({src[s['id']]['url']})" + (f" ({s['location']})" if s["location"] else "")
                          for s in r["sources"])
        notes = [links]
        if r["evidence_type"] != "vendor_statement":
            notes.append(f"Evidence: {r['evidence_type'].replace('_', ' ')}.")
        notes += [x for x in (r["conditions"], r["limitations"]) if x]
        if r["key_protection"] not in ("unknown", "not_applicable"):
            notes.append(f"Key protection: {r['key_protection'].replace('_', ' ')}.")
        if r["conflicts"]:
            notes.append(f"**Conflict:** {r['conflicts']}")
        rows.append("| " + " | ".join(cell(x) for x in (
            r["product"] if r["product"].startswith(r["vendor"]) or r["vendor"].startswith(r["product"]) else f"{r['vendor']} {r['product']}",
            release,
            LABEL[r["function"]], LABEL.get(r["stack_depth"], r["stack_depth"]), where(r), mechanism(r), state,
            " · ".join(notes))) + " |")
    n = len(rows) - 2
    lead = (f"*Generated from [readiness.json](readiness.json) by `check_readiness.py`: {n} records, as of {doc['as_of']}. "
            "Edit the JSON, not this table.*")
    return "\n".join([BEGIN, lead, "", *rows, END])


def main():
    doc = json.loads(DATA.read_text())
    bad = problems(doc)
    for category, path in VIEWS.items() if not bad else ():  # a table built from broken records would mislead
        text = path.read_text()
        if text.count(BEGIN) != 1 or text.count(END) != 1:
            bad.append(f"{path.name}: needs exactly one {BEGIN} ... {END} block")
            continue
        new = re.sub(re.escape(BEGIN) + r".*?" + re.escape(END), lambda m: table(doc, category), text, flags=re.S)
        if new != text:
            if "--write" in sys.argv:
                path.write_text(new)
                print(f"{path.name}: table rewritten")
            else:
                bad.append(f"{path.name}: table is out of date; run with --write")
    counts = {}
    for r in doc["records"]:
        counts[r.get("category")] = counts.get(r.get("category"), 0) + 1
    print(f"{len(doc['records'])} records ({', '.join(f'{k}: {v}' for k, v in sorted(counts.items(), key=str))}), "
          f"{len(doc['sources'])} sources, {len(bad)} problems")
    for b in bad:
        print("  " + b)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
