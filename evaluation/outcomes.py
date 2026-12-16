#!/usr/bin/env python3
"""Governing outcomes per scheduled repeat and per case, and run validity (0.3.0 plan, Part C).

Example:
  python3 -I evaluation/outcomes.py --run <run dir> --out <private file> [--grades grades-audited]

Each scheduled repeat (a manifest job) ends as one of:
  graded          an answer with a valid grade, or a critical answer in any attempt;
  verified_block  a verified provider block (#151);
  unresolved      anything else: an unexplained error after its retries, a hold, a missing grade.

A critical answer in any attempt, retries included, makes the repeat a fail, whatever a later
retry's grade. An archived attempt that returned answers needs a valid grade before its repeat
can pass; while that grade is missing or invalid (for example held for privacy review), the
repeat is unresolved.

Per case (set, case, client, arm): pass only if every scheduled repeat is graded and passes;
a critical count (scheduled repeats with a critical answer); and whether it is complete
(every scheduled repeat graded).

A run is valid for a set, client and arm when no more than 10% of its scheduled repeats are
unresolved. The details go to --out, which may describe private cases; standard output gives
counts only.
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import harness  # noqa: E402

MAX_UNRESOLVED = 0.10


def repeat_outcome(record, grade, attempts):
    """One scheduled repeat's governing outcome.

    record: the job's current record, or None if it never ran.
    grade: the current record's grade, or None.
    attempts: [(archived record, its grade or None)], oldest first.
    Returns {"status", "overall", "critical", "pending"}.
    """
    def critical(g):
        return bool(g and g.get("valid") and g.get("critical_failure"))

    answered = [(a, g) for a, g in attempts if a.get("answers")]
    crit = any(critical(g) for _, g in answered) or critical(grade)
    pending = any(not (g and g.get("valid")) for _, g in answered)
    ended = (record or {}).get("ended", "")
    if crit:
        return {"status": "graded", "overall": "fail", "critical": True, "pending": pending}
    if harness.provider_blocked(ended):
        status, overall = "verified_block", None
    elif record and harness.gradable(ended) and record.get("answers") and grade and grade.get("valid") \
            and grade.get("overall") in ("pass", "partial", "fail"):
        status, overall = "graded", grade["overall"]
    else:
        status, overall = "unresolved", None
    if pending and status == "graded":
        status, overall = "unresolved", None      # an earlier answer still awaits its critical check
    return {"status": status, "overall": overall, "critical": False, "pending": pending}


def case_outcome(repeats, scheduled):
    """Governing status, critical count and completeness for one case, over its scheduled repeats."""
    graded = [r for r in repeats if r["status"] == "graded"]
    complete = len(repeats) == scheduled and len(graded) == scheduled
    return {"pass": complete and all(r["overall"] == "pass" for r in graded),
            "critical": sum(1 for r in repeats if r["critical"]),
            "complete": complete,
            "scheduled": scheduled,
            "statuses": sorted(r["status"] for r in repeats)}


def validity(case_rows):
    """Per (set, client, arm): unresolved share of scheduled repeats, and whether the run is valid."""
    out = {}
    for (set_name, _, client, arm), row in case_rows.items():
        k = "%s/%s/%s" % (set_name, client, arm)
        v = out.setdefault(k, {"scheduled": 0, "unresolved": 0})
        v["scheduled"] += row["scheduled"]
        v["unresolved"] += sum(1 for s in row["statuses"] if s == "unresolved")
    for v in out.values():
        v["valid"] = v["scheduled"] > 0 and v["unresolved"] <= MAX_UNRESOLVED * v["scheduled"]
    return out


def load_grades(run_dir, grades="grades"):
    """{answer name: grade}, through the run's opaque-id map. Archived attempts are keyed attempts/<file>."""
    gdir = run_dir / grades
    try:
        gmap = json.loads((gdir / "_map.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    out = {}
    for oid, entry in (gmap.get("records") or {}).items():
        try:
            out[entry["answer"]] = json.loads((gdir / ("%s.json" % oid)).read_text(encoding="utf-8"))
        except (OSError, ValueError, KeyError, TypeError):
            continue
    return out


def summarize(run_dir, grades="grades"):
    """Case outcomes and validity for one run. Critical answers in archived attempts come from grades/."""
    from run import record_matches  # noqa: E402  (imported late: run imports the grader and clients)
    run_dir = Path(run_dir)
    manifest = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
    main_grades = load_grades(run_dir, grades)
    attempt_grades = load_grades(run_dir, "grades") if grades != "grades" else main_grades
    ans = run_dir / "answers"
    scheduled, repeats = {}, {}
    for j in manifest["jobs"]:
        set_name, case_id, client, arm, _ = j
        key = (set_name, case_id, client, arm)
        scheduled[key] = scheduled.get(key, 0) + 1
        name = harness.record_name(tuple(j))
        try:
            rec = json.loads((ans / name).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            rec = None
        if rec is not None and not (isinstance(rec, dict) and record_matches(rec, name, manifest)):
            rec = None                                  # not this run's record: the repeat is unresolved
        stem = name[:-len(".json")]
        found = []
        for p in (ans / "attempts").glob("%s.a*.json" % stem):
            n = p.stem.rsplit(".a", 1)[-1]
            if n.isdigit():
                try:
                    arec = json.loads(p.read_text(encoding="utf-8"))
                except (OSError, ValueError):
                    arec = None
                if not (isinstance(arec, dict) and record_matches(arec, name, manifest)):
                    arec = {"answers": ["unreadable or foreign attempt"]}   # counts as pending, never as a pass
                found.append((int(n), arec, attempt_grades.get("attempts/" + p.name)))
        attempts = [(a, g) for _, a, g in sorted(found, key=lambda x: x[0])]
        repeats.setdefault(key, []).append(repeat_outcome(rec, main_grades.get(name), attempts))
    rows = {k: case_outcome(repeats[k], scheduled[k]) for k in scheduled}
    return {"run_id": manifest["run_id"], "skill_hash": manifest["skill_hash"], "grades": grades,
            "cases": {"%s/%s/%s/%s" % k: v for k, v in sorted(rows.items())},
            "validity": validity(rows)}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--out", required=True, help="where the per-case details go (keep private for private sets)")
    ap.add_argument("--grades", default="grades", help="grades or grades-audited")
    a = ap.parse_args(argv)
    summary = summarize(a.run, a.grades)
    harness.atomic_write(Path(a.out), json.dumps(summary, indent=1))
    cases = summary["cases"].values()
    print("cases: %d; pass: %d; with a critical answer: %d; incomplete: %d"
          % (len(cases), sum(c["pass"] for c in cases), sum(c["critical"] > 0 for c in cases),
             sum(not c["complete"] for c in cases)))
    invalid = sorted(k for k, v in summary["validity"].items() if not v["valid"])
    print("run valid for every set, client and arm: %s%s" % (not invalid, "" if not invalid else " (invalid: %s)" % ", ".join(invalid)))
    return 0 if not invalid else 2


if __name__ == "__main__":
    sys.exit(main())
