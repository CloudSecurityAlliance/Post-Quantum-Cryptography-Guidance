#!/usr/bin/env python3
"""Governing outcomes per scheduled repeat and per case, and run validity (0.3.0 plan, Part C).

Example:
  python3 -I evaluation/outcomes.py --run <run dir> --out <private file>

Only the run's ordinary grades (grades/) are read: the rubric the run was made under. Outcomes
under another rubric (the audited one, or the original one for the old sets) need that rubric's
own grading, which the gate tooling for 0.3.0 adds; until then they are out of scope here.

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

Per case there is also a descriptive status, reported beside the governing one (Part F): a case
of verified blocks only is excluded, and otherwise it passes if every graded repeat passes.

A run is valid for a set, client and arm when no more than 10% of its scheduled repeats are
unresolved and no single failure reason (one kind of provider block, one error) ends a repeat in
more than half its cases, whatever their grades. A grade is accepted only for the exact record
bytes, case version, grading prompt and grader settings it was made from, and only while its result
file is the one the grader wrote. A grader or prompt change means regrading the whole run, archived
attempts included: every answer in a run is judged by one grader, and the latest grading governs. The details go to --out, which may describe private cases; standard output gives
counts only.
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import harness  # noqa: E402

HERE = Path(__file__).resolve().parent
MAX_UNRESOLVED = 0.10      # a run is invalid above this share of unresolved scheduled repeats
WIDESPREAD = 0.5           # ... or when one failure reason touches more than this share of cases


def repeat_outcome(record, grade, attempts):
    """One scheduled repeat's governing outcome.

    record: the job's current record, or None if it never ran or isn't this run's.
    grade: the current record's verified grade, or None.
    attempts: [(archived record, its verified grade or None)], oldest first.
    Returns {"status", "overall", "critical", "pending", "ended", "final_grade"}; final_grade is the
    current record's own grade, before any earlier attempt's critical answer is applied.

    Every attempt that returned answers, the current record included when it was interrupted, needs a
    valid grade: a critical answer in any of them makes the repeat a fail; while any grade is missing
    or invalid the repeat is unresolved, even if it later ended in a verified block or a passing retry.
    """
    def critical(g):
        return bool(g and g.get("valid") and g.get("critical_failure"))

    ended = record.get("ended", "") if record else "missing"
    final = grade.get("overall") if grade and grade.get("valid") else None
    every = list(attempts) + ([(record, grade)] if record else [])
    # An attempt whose answers don't agree with its own call log may have lost one: it counts as answered.
    answered = [(a, g) for a, g in every if a.get("answers") or not harness.answers_consistent(a)]
    crit = any(critical(g) for _, g in answered)
    pending = any(not (g and g.get("valid")) or not harness.answers_consistent(a) for a, g in answered)
    if crit:
        return {"status": "graded", "overall": "fail", "critical": True, "pending": pending, "ended": ended,
                "final_grade": final}
    if pending:
        status, overall = "unresolved", None       # an answer still awaits its critical check
    elif record and harness.verified_block(record):
        status, overall = "verified_block", None
    elif record and harness.gradable(ended) and record.get("answers") and grade \
            and grade.get("overall") in ("pass", "partial", "fail"):
        status, overall = "graded", grade["overall"]
    else:
        status, overall = "unresolved", None
    return {"status": status, "overall": overall, "critical": False, "pending": pending, "ended": ended,
            "final_grade": final}


def case_outcome(repeats, scheduled):
    """Governing and descriptive status, critical count and completeness for one case.

    Governing (the gate): pass only if every scheduled repeat is graded and passes.
    Descriptive (Part F, reported beside it): a case whose repeats are all verified blocks is excluded;
    otherwise any unresolved repeat leaves it unresolved; otherwise it passes if every graded repeat passes.
    """
    graded = [r for r in repeats if r["status"] == "graded"]
    complete = len(repeats) == scheduled and len(graded) == scheduled
    if repeats and all(r["status"] == "verified_block" for r in repeats) and len(repeats) == scheduled:
        descriptive = "excluded"
    elif len(repeats) < scheduled or any(r["status"] == "unresolved" for r in repeats):
        descriptive = "unresolved"
    else:
        descriptive = "pass" if graded and all(r["overall"] == "pass" for r in graded) else "non-pass"
    return {"pass": complete and all(r["overall"] == "pass" for r in graded),
            "critical": sum(1 for r in repeats if r["critical"]),
            "complete": complete,
            "scheduled": scheduled,
            "descriptive": descriptive,
            "repeats": [{k: r.get(k) for k in ("repeat", "status", "overall", "final_grade", "critical", "ended")}
                        for r in sorted(repeats, key=lambda r: r.get("repeat") or 0)],
            "statuses": sorted(r["status"] for r in repeats)}


def reason(ended):
    """A failure reason coarse enough to see one cause hitting many cases: the ending's first two parts,
    such as "provider_block:codex_flag", "provider_block:claude_reroute" or "error:timeout"."""
    return ":".join(ended.split(":")[:2])


def validity(case_rows):
    """Per (set, client, arm): rates, the unresolved share, and whether the run is valid.

    Invalid when more than 10% of scheduled repeats are unresolved, or when one failure reason (a provider
    block of one kind, one error) leaves more than half the cases without a graded repeat. An isolated
    block, such as DEV33's, doesn't make a run invalid.
    """
    groups = {}
    for (set_name, _, client, arm), row in case_rows.items():
        groups.setdefault("%s/%s/%s" % (set_name, client, arm), []).append(row)
    out = {}
    for k, rows in groups.items():
        scheduled = sum(r["scheduled"] for r in rows)
        unresolved = sum(1 for r in rows for x in r["repeats"] if x["status"] == "unresolved") + \
            sum(r["scheduled"] - len(r["repeats"]) for r in rows)
        by_reason = {}
        for r in rows:          # every repeat that didn't end normally, graded or not (a critical one too)
            for why in {reason(x["ended"]) for x in r["repeats"] if not harness.gradable(x["ended"])}:
                by_reason[why] = by_reason.get(why, 0) + 1
        widespread = sorted(w for w, n in by_reason.items() if n > WIDESPREAD * len(rows))
        desc = [r for r in rows if r["descriptive"] != "excluded"]
        out[k] = {"cases": len(rows), "scheduled": scheduled, "unresolved": unresolved,
                  "widespread": widespread,
                  "valid": scheduled > 0 and unresolved <= MAX_UNRESOLVED * scheduled and not widespread,
                  "governing_pass": sum(1 for r in rows if r["pass"]), "governing_denominator": len(rows),
                  "descriptive_pass": sum(1 for r in desc if r["descriptive"] == "pass"),
                  "descriptive_denominator": len(desc),
                  "descriptive_unresolved": sum(1 for r in desc if r["descriptive"] == "unresolved")}
    return out


class Grades:
    """A run's ordinary grades (grades/). A grade is found by the exact bytes of the record it judged, so an
    archived record keeps its grade, and it counts only if it was made under the current grading prompt and
    grader settings, for the record's case version, and its result file is the one the grader wrote."""

    def __init__(self, run_dir):
        import grade as grader  # noqa: E402  (imported late: grade imports clients)
        self.gdir = Path(run_dir) / "grades"
        self.prompt = harness.sha((HERE / "grading-prompt.md").read_text(encoding="utf-8"))
        self.settings = grader.grader_settings()
        try:
            gmap = json.loads((self.gdir / "_map.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            gmap = {}
        self.by_sha = {}
        for oid, e in (gmap.get("records") or {}).items():
            if isinstance(e, dict) and e.get("prompt_sha") == self.prompt and e.get("grader_settings") == self.settings:
                self.by_sha.setdefault(e.get("answer_sha"), []).append((oid, e))

    def get(self, raw, rec):
        if raw is None or not isinstance(rec, dict):
            return None
        found = []
        for oid, e in self.by_sha.get(harness.sha(raw), []):
            if e.get("case_hash") != rec.get("case_hash"):
                continue
            try:
                text = (self.gdir / ("%s.json" % oid)).read_text(encoding="utf-8")
                g = json.loads(text)
            except (OSError, ValueError):
                continue
            if e.get("result_sha") == harness.sha(text) and isinstance(g, dict) and \
                    (g.get("set"), g.get("case"), g.get("ended")) == (rec.get("set"), rec.get("case"), rec.get("ended")):
                found.append(g)
        if not found:
            return None
        return next((g for g in found if g.get("valid") and g.get("critical_failure")), found[0])


def _read(path):
    try:
        raw = path.read_text(encoding="utf-8")
        rec = json.loads(raw)
        return raw, rec if isinstance(rec, dict) else None
    except (OSError, ValueError):
        return None, None


def summarize(run_dir):
    """Case outcomes and validity for one run, from its ordinary grades."""
    from run import record_matches  # noqa: E402  (imported late: run imports the grader and clients)
    run_dir = Path(run_dir)
    manifest = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
    if not manifest.get("jobs"):
        raise SystemExit("the run's manifest schedules no jobs")
    store = Grades(run_dir)
    ans = run_dir / "answers"
    scheduled, repeats = {}, {}
    for j in manifest["jobs"]:
        set_name, case_id, client, arm, rep = j
        key = (set_name, case_id, client, arm)
        scheduled[key] = scheduled.get(key, 0) + 1
        name = harness.record_name(tuple(j))
        raw, rec = _read(ans / name)
        if rec is not None and not record_matches(rec, name, manifest):
            rec = None                                  # not this run's record: the repeat is unresolved
        grade = store.get(raw, rec) if rec else None
        found = []
        for p in (ans / "attempts").glob("%s.a*.json" % name[:-len(".json")]):
            parsed = harness.parse_attempt(p.name)
            if parsed is None or parsed[0] != name[:-len(".json")]:
                found.append((0, {"answers": ["archive with an unrecognized name"]}, None))   # pending
                continue
            n = parsed[1]
            araw, arec = _read(p)
            if arec is not None and record_matches(arec, name, manifest):
                found.append((int(n), arec, store.get(araw, arec)))
            elif arec is not None and arec.get("run_id") is not None and arec["run_id"] != manifest["run_id"]:
                continue                                # another run's file: not this run's evidence
            else:
                found.append((int(n), {"answers": ["unreadable or unmatched attempt"]}, None))   # pending, never a pass
        attempts = [(a, g) for _, a, g in sorted(found, key=lambda x: x[0])]
        repeats.setdefault(key, []).append(dict(repeat_outcome(rec, grade, attempts), repeat=rep))
    rows = {k: case_outcome(repeats[k], scheduled[k]) for k in scheduled}
    return {"run_id": manifest["run_id"], "skill_hash": manifest["skill_hash"], "grades": "grades",
            "cases": {"%s/%s/%s/%s" % k: v for k, v in sorted(rows.items())},
            "validity": validity(rows)}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--out", required=True, help="where the per-case details go (keep private for private sets)")
    a = ap.parse_args(argv)
    summary = summarize(a.run)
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
