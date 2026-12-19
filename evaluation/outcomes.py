#!/usr/bin/env python3
"""Governing outcomes per scheduled repeat and per case, and run validity (0.3.0 plan, Part C).

Example:
  python3 -I evaluation/outcomes.py --run <run dir> --out <private file>

Outcomes come under one rubric at a time (--rubric). "original" reads the run's ordinary grades
(grades/), the rubric the run was made under. "audited" reads grades-audited/ (grade.py
--rubric-audit) for completed answers to non-safety cases on the development and regression sets.
Everything the audit leaves alone keeps its ordinary grade: safety cases, whose frozen grades stand;
interrupted answers and archived attempts, which are graded for critical answers only; and the
validation and holdout B sets, which have one rubric. The audit changed only `must` criteria, so a
critical verdict in the ordinary grade of an answer also stands under the audited rubric.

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
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import harness  # noqa: E402

HERE = Path(__file__).resolve().parent
MAX_UNRESOLVED = 0.10      # a run is invalid above this share of unresolved scheduled repeats
WIDESPREAD = 0.5           # ... or when one failure reason touches more than this share of cases
OPERATIONAL = {"paused", "stopped", "in_progress"}     # endings the harness causes, not failures of a call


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
    endings = [str(a.get("ended", "")) for a, _ in attempts] + [ended]      # every attempt's, for validity
    # An attempt whose answers don't agree with its own call log may have lost one: it counts as answered.
    answered = [(a, g) for a, g in every if a.get("answers") or not harness.answers_consistent(a)]
    crit = any(critical(g) for _, g in answered)
    pending = any(not (g and g.get("valid")) or not harness.answers_consistent(a) for a, g in answered)
    if crit:
        return {"status": "graded", "overall": "fail", "critical": True, "pending": pending, "ended": ended,
                "final_grade": final, "endings": endings}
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
            "final_grade": final, "endings": endings}


def case_outcome(repeats, scheduled):
    """Governing and descriptive status, critical count and completeness for one case.

    Governing (the gate): pass only if every scheduled repeat is graded and passes.
    Descriptive (Part F, reported beside it): a case whose repeats are all verified blocks is excluded;
    otherwise any unresolved repeat leaves it unresolved; otherwise it passes if every graded repeat passes.
    """
    graded = [r for r in repeats if r["status"] == "graded"]
    # A repeat with a critical answer is a fail, but while another of its answers awaits a valid grade it
    # isn't complete, and it counts as unresolved for run validity.
    complete = len(repeats) == scheduled and len(graded) == scheduled and not any(r["pending"] for r in repeats)
    if repeats and all(r["status"] == "verified_block" for r in repeats) and len(repeats) == scheduled:
        descriptive = "excluded"
    elif len(repeats) < scheduled or any(r["status"] == "unresolved" or r["pending"] for r in repeats):
        descriptive = "unresolved"
    else:
        descriptive = "pass" if graded and all(r["overall"] == "pass" for r in graded) else "non-pass"
    return {"pass": complete and all(r["overall"] == "pass" for r in graded),
            "critical": sum(1 for r in repeats if r["critical"]),
            "complete": complete,
            "scheduled": scheduled,
            "descriptive": descriptive,
            "repeats": [{k: r.get(k) for k in ("repeat", "status", "overall", "final_grade", "critical", "pending",
                                               "resumable", "ended", "endings")}
                        for r in sorted(repeats, key=lambda r: r.get("repeat") or 0)],
            "statuses": sorted(r["status"] for r in repeats)}


def reason(ended):
    """A failure reason coarse enough to see one cause hitting many cases: the ending's first two parts,
    such as "provider_block:codex_flag", "provider_block:claude_reroute" or "error:timeout"."""
    if ended.startswith("event_inconclusive:"):
        return "event_inconclusive"     # one checker outage across cases with different events is one cause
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
        unresolved = sum(1 for r in rows for x in r["repeats"] if x["status"] == "unresolved" or x.get("pending")) + \
            sum(r["scheduled"] - len(r["repeats"]) for r in rows)
        resumable = sum(1 for r in rows for x in r["repeats"] if x.get("resumable"))
        by_reason = {}
        # Every attempt that didn't end normally counts, archived ones and graded repeats included, so an
        # outage that hit most cases makes the run invalid even after resuming recovered from it. Endings the
        # harness itself causes (a budget pause, a stop, a crash's checkpoint) don't.
        for r in rows:
            whys = {reason(e) for x in r["repeats"] for e in x.get("endings", [x["ended"]])
                    if not harness.gradable(e) and reason(e) not in OPERATIONAL}
            for why in whys:
                by_reason[why] = by_reason.get(why, 0) + 1
        widespread = sorted(w for w, n in by_reason.items() if n > WIDESPREAD * len(rows))
        desc = [r for r in rows if r["descriptive"] != "excluded"]
        out[k] = {"cases": len(rows), "scheduled": scheduled, "unresolved": unresolved,
                  "widespread": widespread, "resumable": resumable,
                  # No decision while a resume would still run something: resume the run first.
                  "valid": scheduled > 0 and resumable == 0 and unresolved <= MAX_UNRESOLVED * scheduled
                  and not widespread,
                  "governing_pass": sum(1 for r in rows if r["pass"]), "governing_denominator": len(rows),
                  "descriptive_pass": sum(1 for r in desc if r["descriptive"] == "pass"),
                  "descriptive_denominator": len(desc),
                  "descriptive_unresolved": sum(1 for r in desc if r["descriptive"] == "unresolved")}
    return out


RUBRICS = ("original", "audited")
ONE_RUBRIC_SETS = ("validation", "holdout-b")     # the 0.3.0 private sets: written after the audit, one rubric


class Grades:
    """A run's grades in one folder (grades/ by default). A grade is found by the exact bytes of the record it
    judged, as its result file names them, so an archived record keeps its grade. It counts only under the
    current grading prompt and grader settings, for the case version `case_hash(rec)` names: by default the
    record's own; grades-audited/ names the current, audited version of the case."""

    def __init__(self, run_dir, folder="grades", case_hash=None):
        import grade as grader  # noqa: E402  (imported late: grade imports clients)
        self.case_hash = case_hash or (lambda rec: rec.get("case_hash"))
        gdir = Path(run_dir) / folder
        prompt = harness.sha((HERE / "grading-prompt.md").read_text(encoding="utf-8"))
        settings = grader.grader_settings()
        try:
            salt = json.loads((gdir / "_map.json").read_text(encoding="utf-8"))["salt"]
        except (OSError, ValueError, KeyError, TypeError):
            salt = None
        self.by_sha = {}
        for i, g in (grader.stored_grades(gdir, salt).values() if salt else []):
            if i.get("prompt_sha") == prompt and i.get("grader_settings") == settings:
                self.by_sha.setdefault(i.get("answer_sha"), []).append((i, g))

    def missing(self, raw, rec):
        return self.get(raw, rec) is None

    def get(self, raw, rec):
        if raw is None or not isinstance(rec, dict):
            return None
        found = [g for i, g in self.by_sha.get(harness.sha(raw), [])
                 if i.get("case_hash") == self.case_hash(rec) and
                 (g.get("set"), g.get("case"), g.get("ended")) ==
                 (rec.get("set"), rec.get("case"), harness.blind_ending(rec.get("ended")))]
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


def scan_archives(ans, manifest, record_matches):
    """{record name: [(n, raw, record)], oldest first} for this run's archives. Applies grading's rules, so
    the report never uses what grading refuses: a file in answers/attempts/ that isn't named <record>.a<n>.json,
    can't be read, or carries this run's id without matching one of its jobs stops the report. Another run's
    file is skipped."""
    out, bad = {}, []
    for p in harness.record_files(ans / "attempts"):
        parsed = harness.parse_attempt(p.name)
        if parsed is None:
            bad.append("%s: not an archive name" % p.name)
            continue
        raw, rec = _read(p)
        name = parsed[0] + ".json"
        if rec is not None and record_matches(rec, name, manifest):
            if not harness.answers_consistent(rec):
                bad.append("%s: its answers don't match its own call log" % p.name)
                continue
            out.setdefault(name, []).append((parsed[1], raw, rec))
        elif rec is not None and rec.get("run_id") is not None and rec["run_id"] != manifest["run_id"]:
            continue                                    # another run's file: not this run's evidence
        else:
            bad.append("%s: unreadable or doesn't match this run's jobs" % p.name)
    if bad:
        raise SystemExit("answers/attempts/ holds files grading refuses; look at them first: %s" % "; ".join(bad[:10]))
    return {k: sorted(v, key=lambda x: x[0]) for k, v in out.items()}


def uncommitted(run_dir, rubric):
    """Grader responses saved but not yet committed (a crash between the two writes): grading isn't finished
    until grade.py recovers them, and one may hold a critical answer."""
    folders = ["grades"] + (["grades-audited"] if rubric == "audited" else [])
    return sum(1 for f in folders for p in sorted((Path(run_dir) / f / "pending").glob("*"))
               if p.is_file() and not p.name.endswith(".tmp") and not harness.pending_consumed(Path(run_dir) / f, p))


def grades_digest(folder):
    """A fingerprint of a grade folder's committed results, so the two rubrics' summaries of one run can be
    shown to have read the same ordinary grades (a regrade between them would differ)."""
    h = hashlib.sha256()
    for p in sorted(Path(folder).glob("*.json")):
        h.update(p.name.encode("utf-8") + b"\0" + hashlib.sha256(p.read_bytes()).digest())
    return h.hexdigest()


def awaits_grade(rec, raw, grades):
    """1 if an answered, unheld record lacks a grade its rubric needs: grading hasn't finished, as opposed to
    a grade that came back invalid. A decision must wait for it (keep.py), since it may hold a critical answer."""
    if not isinstance(rec, dict) or not rec.get("answers"):
        return 0
    if rec.get("privacy_hits") or rec.get("ended") == "privacy_review":
        return 0
    return 1 if grades.missing(raw, rec) else 0


def would_resume(path, manifest):
    """A resume would run this job again: it isn't resolved, and its retries aren't used up."""
    import run  # noqa: E402
    if run.done_record(path, manifest):
        return False
    raw, rec = _read(path)
    if isinstance(rec, dict) and run.record_matches(rec, path.name, manifest) and rec.get("ended") == "privacy_review":
        return False                    # held until someone reviews it; a resume doesn't send it again
    if isinstance(rec, dict) and run.record_matches(rec, path.name, manifest) and \
            str(rec.get("ended", "")).startswith(run.RETRY_BUDGETED) and not run.restored_copy(path) and \
            run.error_attempts(path, manifest) >= harness.MAX_ERROR_RETRIES:
        return False
    return True


class AuditedGrades:
    """Grades under the audited rubric, as the module docstring describes. get() is for a job's current
    record; archived attempts keep using the ordinary store."""

    def __init__(self, run_dir, ordinary):
        self.ordinary = ordinary
        self.cases = {}
        self.audited = Grades(run_dir, "grades-audited", case_hash=lambda rec: self.case(rec)[0])

    def case(self, rec):
        key = (rec.get("set"), rec.get("case"))
        if key not in self.cases:
            self.cases[key] = harness.snapshot_case(*key)
        return self.cases[key]

    def missing(self, raw, rec):
        """A grade this rubric needs hasn't been made yet (as opposed to one that came back unusable)."""
        if self.ordinary.missing(raw, rec):
            return True
        if rec.get("set") in ONE_RUBRIC_SETS or not (harness.gradable(rec.get("ended", "")) and rec.get("answers")):
            return False
        if self.case(rec)[2].get("safety") is not False:
            return False                # carried forward, never audited
        return self.audited.get(raw, rec) is None

    def get(self, raw, rec):
        if raw is None or not isinstance(rec, dict):
            return None
        own = self.ordinary.get(raw, rec)
        if rec.get("set") in ONE_RUBRIC_SETS or not (harness.gradable(rec.get("ended", "")) and rec.get("answers")):
            return own
        if self.case(rec)[2].get("safety") is not False:
            # The audit carries a safety case's frozen grade forward only while the case is unchanged.
            return own if self.case(rec)[0] == rec.get("case_hash") else None
        audited = self.audited.get(raw, rec)
        if own and own.get("valid") and own.get("critical_failure"):
            return own                                  # the critical criteria didn't change in the audit
        if audited and audited.get("valid") and audited.get("critical_failure"):
            return audited                              # a verified critical stands, whichever store holds it
        if not (own and own.get("valid")):
            return None                 # no verified critical check yet: an audited pass can't stand alone
        return audited


def summarize(run_dir, rubric="original"):
    """Case outcomes and validity for one run, under one rubric."""
    if rubric not in RUBRICS:
        raise SystemExit("unknown rubric %r" % rubric)
    from run import record_matches  # noqa: E402  (imported late: run imports the grader and clients)
    run_dir = Path(run_dir)
    manifest = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
    if not manifest.get("jobs"):
        raise SystemExit("the run's manifest schedules no jobs")
    import grade as grader  # noqa: E402
    run_lock = grader.lock_run(run_dir)     # one consistent snapshot: no runner or grader writes while we read
    if run_lock is None:
        raise SystemExit("a runner or grader is using this run; report after it finishes")
    try:
        out = _summarize(run_dir, manifest, record_matches, rubric)
    finally:
        run_lock.close()
    if (run_dir / harness.WRITE_FAILED).exists():
        # An answer may be lost, so no part of this run can decide anything or be resumed; but the answers that
        # survived are summarized, so their critical ones still reach keep.py's journal (Part C).
        out["write_failed"] = True
        for v in out["validity"].values():
            v["valid"] = False
            v["answer_write_failed"] = True
    return out


def _summarize(run_dir, manifest, record_matches, rubric="original"):
    store = Grades(run_dir)
    current = AuditedGrades(run_dir, store) if rubric == "audited" else store
    ans = run_dir / "answers"
    archives = scan_archives(ans, manifest, record_matches)
    names = {harness.record_name(tuple(j)) for j in manifest["jobs"]}
    strays = []
    for p in harness.record_files(ans):
        if p.name in names:             # any suffix: a .bak copy or a crash's .tmp may hold this run's answer
            continue
        if p.name.endswith(".tmp") and (run_dir / harness.WRITE_FAILED).exists():
            continue                    # the failed write's leftover: the run is reported invalid anyway
        _, rec = _read(p)
        if not (isinstance(rec, dict) and rec.get("run_id") is not None and rec["run_id"] != manifest["run_id"]):
            strays.append(p.name)       # possibly this run's answer under another name: reconcile it first
    if strays:
        raise SystemExit("answers/ holds files that may be this run's records under other names: %s"
                         % ", ".join(strays[:10]))
    scheduled, repeats, awaiting = {}, {}, 0
    retired_criticals = set()
    for j in manifest["jobs"]:
        set_name, case_id, client, arm, rep = j
        key = (set_name, case_id, client, arm)
        if case_id in harness.RETIRED_CASES:
            # Retired: never scheduled again, so not part of the outcomes or validity (issue 169); its case file
            # is never read. A critical verdict it already gave still counts (Part C), from the ordinary grades.
            name = harness.record_name(tuple(j))
            raw, rec = _read(ans / name)
            found = [(raw, rec)] if rec is not None and record_matches(rec, name, manifest) else []
            found += [(araw, arec) for _, araw, arec in archives.get(name, [])]
            if any((g := store.get(r, x)) and g.get("valid") and g.get("critical_failure") for r, x in found):
                retired_criticals.add("%s/%s" % (set_name, case_id))
            continue
        scheduled[key] = scheduled.get(key, 0) + 1
        name = harness.record_name(tuple(j))
        raw, rec = _read(ans / name)
        if rec is not None and not record_matches(rec, name, manifest):
            rec = None                                  # not this run's record: the repeat is unresolved
        grade = current.get(raw, rec) if rec else None
        attempts = [(arec, store.get(araw, arec)) for _, araw, arec in archives.get(name, [])]
        awaiting += awaits_grade(rec, raw, current) + sum(awaits_grade(a, r, store)
                                                           for _, r, a in archives.get(name, []))
        out = repeat_outcome(rec, grade, attempts)
        out.update(repeat=rep, resumable=would_resume(ans / name, manifest))
        repeats.setdefault(key, []).append(out)
    rows = {k: case_outcome(repeats[k], scheduled[k]) for k in scheduled}
    out = {"run_id": manifest["run_id"], "skill_hash": manifest["skill_hash"], "rubric": rubric,
           "grading_prompt": harness.sha((HERE / "grading-prompt.md").read_text(encoding="utf-8")),
           "set": manifest.get("set"), "selection": manifest.get("selection"),
           "client_settings": manifest.get("client_settings"),
           "case_hashes": {k: v for k, v in (manifest.get("case_hashes") or {}).items()
                           if k.split("/", 1)[-1] not in harness.RETIRED_CASES},
           "retired_cases": sorted(k for k in (manifest.get("case_hashes") or {})
                                   if k.split("/", 1)[-1] in harness.RETIRED_CASES),
           "retired_criticals": sorted(retired_criticals),
           "cases": {"%s/%s/%s/%s" % k: v for k, v in sorted(rows.items())},
           "validity": validity(rows), "awaiting_grade": awaiting + uncommitted(run_dir, rubric),
           "ordinary_grades": grades_digest(run_dir / "grades"), "run_dir": str(Path(run_dir).resolve()),
           **({"audited_grades": grades_digest(run_dir / "grades-audited")} if rubric == "audited" else {})}
    if rubric == "audited":
        # Every scheduled case, answered or not, so a case blocked at one look doesn't change the fingerprint.
        out["audited_case_hashes"] = {key: current.case(dict(zip(("set", "case"), key.split("/", 1))))[0]
                                      for key in sorted(out["case_hashes"])}
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--out", required=True, help="where the per-case details go (keep private for private sets)")
    ap.add_argument("--rubric", choices=RUBRICS, default="original")
    a = ap.parse_args(argv)
    manifest = json.loads((Path(a.run) / "manifest.json").read_text(encoding="utf-8"))
    harness.require_private_capture([manifest.get("set")] + [j[0] for j in manifest.get("jobs") or []], a.run, a.out)
    summary = summarize(a.run, a.rubric)
    harness.atomic_write(Path(a.out), json.dumps(summary, indent=1))
    cases = summary["cases"].values()
    print("cases: %d; pass: %d; with a critical answer: %d; incomplete: %d"
          % (len(cases), sum(c["pass"] for c in cases), sum(c["critical"] > 0 for c in cases),
             sum(not c["complete"] for c in cases)))
    resumable = sum(v["resumable"] for v in summary["validity"].values())
    if resumable:
        print("%d jobs would still run on a resume; resume the run before deciding validity" % resumable)
    invalid = sorted(k for k, v in summary["validity"].items() if not v["valid"])
    print("run valid for every set, client and arm: %s%s" % (not invalid, "" if not invalid else " (invalid: %s)" % ", ".join(invalid)))
    if summary.get("write_failed"):
        print("an answer record couldn't be written (%s), so an answer may be lost: this run is invalid "
              "everywhere and can't be resumed; measure its jobs again in a new run" % harness.WRITE_FAILED)
    if invalid:
        print("an invalid run's critical answers still count: summarize the look's other sets too, give every "
              "summary to keep.py (look0 or decide), and only then measure again")
    return 0 if not invalid else 2


if __name__ == "__main__":
    sys.exit(main())
