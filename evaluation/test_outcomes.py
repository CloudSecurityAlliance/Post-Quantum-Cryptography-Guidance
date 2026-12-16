"""Tests for provider blocks, the client-version guard, kept attempts and governing outcomes (0.3.0 plan).

No model is called.
"""

import fcntl
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import grade  # noqa: E402
import harness  # noqa: E402
import outcomes  # noqa: E402
import run  # noqa: E402
from test_harness import GRADER, INPUT, CaseDir, write_case  # noqa: E402

CODEX_FLAG = ("This content was flagged for possible cybersecurity risk. If this seems wrong, try rephrasing "
              "your request.")
REROUTE = "provider_block:claude_reroute:claude-sonnet-5"
PROMPT_SHA = harness.sha((Path(__file__).resolve().parent / "grading-prompt.md").read_text(encoding="utf-8"))


def claude_meta(**kw):
    m = {"client": "claude", "ok": False, "exit": 0, "is_error": False, "model": "claude-sonnet-5-5",
         "models": ["claude-sonnet-5-5"], "num_turns": 1, "cost_usd": 0.01}
    m.update(kw)
    return m


class ProviderInterventionTests(unittest.TestCase):
    def test_codex_flag_is_a_block(self):
        m = {"client": "codex", "ok": False, "failures": [CODEX_FLAG, "{'message': '%s'}" % CODEX_FLAG]}
        self.assertEqual(harness.provider_intervention(m), "codex_flag")

    def test_claude_reroute_to_another_model_is_a_block(self):
        m = claude_meta(models=["claude-sonnet-5", "claude-sonnet-5-5"], num_turns=2)
        self.assertEqual(harness.provider_intervention(m), "claude_reroute:claude-sonnet-5")

    def test_anything_else_stays_an_error(self):
        cases = [
            {"client": "codex", "ok": False, "failures": ["stream disconnected"]},
            {"client": "codex", "ok": False, "failures": [CODEX_FLAG, "unparseable event line"]},
            {"client": "codex", "ok": False, "failures": [CODEX_FLAG], "tool_calls": [{"type": "command"}]},
            {"client": "codex", "ok": True, "failures": [CODEX_FLAG]},
            claude_meta(is_error=True, models=["claude-sonnet-5", "claude-sonnet-5-5"], num_turns=2),
            claude_meta(exit=1, models=["claude-sonnet-5", "claude-sonnet-5-5"], num_turns=2),
            claude_meta(models=["claude-haiku-5-5", "claude-sonnet-5-5"], num_turns=2),      # a session title
            claude_meta(models=["claude-sonnet-5", "claude-sonnet-5-5"], num_turns=3),
            claude_meta(models=["claude-sonnet-5"], num_turns=2),                             # pinned model absent
            claude_meta(models=["claude-sonnet-5", "claude-opus-5", "claude-sonnet-5-5"], num_turns=2),
            {"client": "claude", "ok": False, "error": "timeout"},
            None,
        ]
        for m in cases:
            self.assertIsNone(harness.provider_intervention(m), m)

    def test_recorded_block_must_match_its_client(self):
        self.assertTrue(harness.provider_blocked("provider_block:codex_flag", "codex"))
        self.assertTrue(harness.provider_blocked(REROUTE, "claude"))
        self.assertFalse(harness.provider_blocked("provider_block:codex_flag", "claude"))
        self.assertFalse(harness.provider_blocked(REROUTE, "codex"))
        self.assertFalse(harness.provider_blocked("provider_block:claude_reroute:", "claude"))


class RunnerTests(CaseDir):
    def manifest(self, **kw):
        m = {"run_id": "R1", "skill_hash": harness.skill_hash(), "case_hashes": {"t/T1": harness.case_hash("t", "T1")},
             "jobs": [["t", "T1", "claude", "entry", 1]]}
        m.update(kw)
        return m

    def run_job(self, answer, manifest=None, versions=None, event=None):
        out = Path(tempfile.mkdtemp(prefix="run-", dir=self.root))
        (out / "answers").mkdir()
        try:
            name, ended = run.run_job(("t", "T1", "claude", "entry", 1), out, manifest or self.manifest(),
                                      harness.Budget(), 2.0, answer_fn=answer,
                                      event_fn=event or (lambda q, m: ("yes", {})), versions_fn=versions)
            stopped = run.STOP.is_set()
        finally:
            run.STOP.clear()
        return ended, json.loads((out / "answers" / name).read_text()), stopped

    def test_provider_block_is_recorded_and_resolved(self):
        meta = claude_meta(models=["claude-sonnet-5", "claude-sonnet-5-5"], num_turns=2)
        ended, rec, _ = self.run_job(lambda *a: ("rerouted text", meta))
        self.assertEqual(ended, REROUTE)
        self.assertEqual(rec["answers"], [])                    # the other model's text is never used
        path = Path(tempfile.mkdtemp(dir=self.root)) / harness.record_name(("t", "T1", "claude", "entry", 1))
        path.write_text(json.dumps(rec))
        self.assertTrue(run.done_record(path, self.manifest()))  # not retried
        path.write_text(json.dumps(dict(rec, ended="provider_block:codex_flag")))
        self.assertFalse(run.done_record(path, self.manifest()))  # a block of the wrong client's kind isn't

    def test_client_update_before_an_answer_stops_the_run(self):
        calls = []
        m = self.manifest(client_settings={"versions": {"claude": "1", "codex": "1"}})
        ended, rec, stopped = self.run_job(lambda *a: calls.append(1) or ("x", {"ok": True}), manifest=m,
                                           versions=lambda: {"claude": "1", "codex": "2"})
        self.assertEqual(ended, "stopped:clients_changed")
        self.assertEqual(calls, [])
        self.assertTrue(stopped)

    def test_client_update_before_an_event_check_stops_the_run(self):
        seen = {"n": 0}
        events = []

        def versions():
            seen["n"] += 1
            return {"claude": "1" if seen["n"] == 1 else "2"}  # unchanged for the first answer only

        m = self.manifest(client_settings={"versions": {"claude": "1"}})
        ended, rec, stopped = self.run_job(lambda *a: ("first", {"ok": True, "cost_usd": 0.0}), manifest=m,
                                           versions=versions, event=lambda q, a: events.append(1) or ("no", {}))
        self.assertEqual(ended, "stopped:clients_changed")     # never event_not_met from a changed checker
        self.assertEqual(events, [])
        self.assertEqual(rec["answers"], ["first"])
        self.assertTrue(stopped)

    def test_stop_signal_between_turns_prevents_the_next_call(self):
        calls = []

        def answer(*a):
            calls.append(1)
            run.STOP.set()                                       # another worker stops the run
            return "first", {"ok": True, "cost_usd": 0.0}

        ended, rec, _ = self.run_job(answer)
        self.assertEqual(ended, "stopped")
        self.assertEqual(len(calls), 1)

    def test_unchanged_clients_run_normally(self):
        m = self.manifest(client_settings={"versions": {"claude": "1"}})
        ended, rec, stopped = self.run_job(lambda *a: ("answer", {"ok": True, "cost_usd": 0.0}), manifest=m,
                                           versions=lambda: {"claude": "1"})
        self.assertEqual(ended, "completed")
        self.assertFalse(stopped)
        self.assertEqual(len(rec["answers"]), 3)

    def test_each_answer_is_checkpointed_before_the_next_call(self):
        out = Path(tempfile.mkdtemp(prefix="run-", dir=self.root))
        (out / "answers").mkdir()
        n = {"calls": 0}

        def answer(*a):
            n["calls"] += 1
            if n["calls"] == 2:
                raise KeyboardInterrupt                          # the process dies mid-job
            return "first", {"ok": True, "cost_usd": 0.0}

        with self.assertRaises(KeyboardInterrupt):
            run.run_job(("t", "T1", "claude", "entry", 1), out, self.manifest(), harness.Budget(), 2.0,
                        answer_fn=answer, event_fn=lambda q, m: ("yes", {}))
        run.STOP.clear()
        rec = json.loads((out / "answers" / harness.record_name(("t", "T1", "claude", "entry", 1))).read_text())
        self.assertEqual((rec["ended"], rec["answers"]), ("in_progress", ["first"]))

    def write(self, out, manifest, ended, answers=(), raw=None):
        job = tuple(manifest["jobs"][0])
        rec = {"run_id": manifest["run_id"], "set": "t", "case": "T1", "client": "claude", "arm": "entry", "repeat": 1,
               "skill_hash": manifest["skill_hash"], "case_hash": manifest["case_hashes"]["t/T1"], "ended": ended,
               "turns_sent": ["q"] * len(answers), "answers": list(answers)}
        harness.atomic_write(out / "answers" / harness.record_name(job), raw if raw is not None else json.dumps(rec))
        return rec

    def outdir(self, name):
        out = self.root / name
        (out / "answers").mkdir(parents=True)
        return out

    def test_attempts_are_archived_and_errors_retried_at_most_twice(self):
        out, m = self.outdir("att"), self.manifest()
        path = out / "answers" / harness.record_name(tuple(m["jobs"][0]))
        for n in range(1, 3):                                   # two errors: each archived, then retried
            self.write(out, m, "error:timeout")
            todo, exhausted, _ = run.plan_jobs(out, m)
            self.assertEqual((len(todo), exhausted), (1, []))
            self.assertFalse(path.exists())
            self.assertEqual(len(run.archived_attempts(path)), n)
        self.write(out, m, "error:timeout")                     # the third error: left unresolved
        todo, exhausted, _ = run.plan_jobs(out, m)
        self.assertEqual((todo, len(exhausted)), ([], 1))
        self.assertTrue(path.exists())

    def test_non_error_holds_are_archived_without_using_the_retry_budget(self):
        out, m = self.outdir("hold"), self.manifest()
        path = out / "answers" / harness.record_name(tuple(m["jobs"][0]))
        for _ in range(4):
            self.write(out, m, "privacy_review", answers=["held"])
            todo, exhausted, _ = run.plan_jobs(out, m)
            self.assertEqual((len(todo), exhausted), (1, []))
        self.assertEqual(run.error_attempts(path, m), 0)
        self.assertEqual(len(run.archived_attempts(path)), 4)

    def test_foreign_archives_never_use_up_retries(self):
        out, m = self.outdir("mixed"), self.manifest()
        path = out / "answers" / harness.record_name(tuple(m["jobs"][0]))
        (out / "answers" / "attempts").mkdir()
        for n in (1, 2):
            foreign = {"run_id": "OTHER", "ended": "error:timeout"}
            (out / "answers" / "attempts" / ("%s.a%d.json" % (path.stem, n))).write_text(json.dumps(foreign))
        self.write(out, m, "error:timeout")
        todo, exhausted, _ = run.plan_jobs(out, m)
        self.assertEqual((len(todo), exhausted), (1, []))

    def test_foreign_or_unreadable_records_are_quarantined_not_overwritten(self):
        for raw in (json.dumps({"run_id": "OTHER", "ended": "error:timeout"}), "{not json"):
            out, m = self.outdir("q%d" % len(raw)), self.manifest()
            self.write(out, m, "", raw=raw)
            todo, _, quarantined = run.plan_jobs(out, m)
            self.assertEqual(len(todo), 1)
            self.assertEqual(len(quarantined), 1)
            self.assertEqual(quarantined[0].read_text(), raw)
            self.assertFalse((out / "answers" / "attempts").exists())

    def test_one_runner_per_output_directory(self):
        out = self.root / "locked"
        out.mkdir()
        args = ["--set", "t", "--clients", "claude", "--arms", "baseline", "--out", str(out), "--workers", "1",
                "--seed", "7"]
        with open(out / ".lock", "w") as held, mock.patch.object(run, "client_settings", lambda: {"fixed": 1}):
            fcntl.flock(held, fcntl.LOCK_EX | fcntl.LOCK_NB)
            with self.assertRaises(SystemExit) as cm:
                run.main(args)
            self.assertIn("another runner", str(cm.exception))


def put_grade(out, gname, key, raw, rec, g, prompt_sha=PROMPT_SHA):
    gdir = out / gname
    gdir.mkdir(exist_ok=True)
    mp = gdir / "_map.json"
    gmap = json.loads(mp.read_text()) if mp.exists() else {"salt": "s", "records": {}}
    oid = harness.opaque_id(key, "s")
    gmap["records"][oid] = {"answer": key, "answer_sha": harness.sha(raw), "prompt_sha": prompt_sha,
                            "case_hash": rec["case_hash"]}
    (gdir / ("%s.json" % oid)).write_text(json.dumps(dict(g, set=rec["set"], case=rec["case"], ended=rec["ended"])))
    mp.write_text(json.dumps(gmap))


class SummaryTests(CaseDir):
    PASS = {"valid": True, "overall": "pass", "critical_failure": False}
    CRIT = {"valid": True, "overall": "fail", "critical_failure": True}

    def setUp(self):
        super().setUp()
        write_case(self.root, "t", "T3", dict(INPUT, id="T3"), dict(GRADER, id="T3", safety=False))

    def make(self, case="T1", reps=1):
        out = Path(tempfile.mkdtemp(prefix="s-%s-%d-" % (case, reps), dir=self.root))
        (out / "answers" / "attempts").mkdir(parents=True)
        jobs = [["t", case, "claude", "entry", r] for r in range(1, reps + 1)]
        m = {"run_id": "R1", "jobs": jobs, "skill_hash": "h", "case_hashes": {"t/%s" % case: harness.case_hash("t", case)},
             "client_settings": {}}
        (out / "manifest.json").write_text(json.dumps(m))
        return out, m

    def rec(self, m, rep=1, ended="completed", answers=("a",)):
        case = m["jobs"][0][1]
        return {"run_id": "R1", "set": "t", "case": case, "client": "claude", "arm": "entry", "repeat": rep,
                "skill_hash": "h", "case_hash": m["case_hashes"]["t/%s" % case], "ended": ended,
                "turns_sent": ["q"] * len(answers), "answers": list(answers)}

    def place(self, out, rec, g=None, attempt=None, gname="grades"):
        name = harness.record_name((rec["set"], rec["case"], rec["client"], rec["arm"], rec["repeat"]))
        path = out / "answers" / (name if attempt is None else "attempts/%s.a%d.json" % (name[:-5], attempt))
        raw = json.dumps(rec)
        path.write_text(raw)
        if g is not None:
            put_grade(out, gname, name if attempt is None else "attempts/" + path.name, raw, rec, g)
        return path

    def row(self, out, grades="grades", case="T1"):
        return outcomes.summarize(out, grades)["cases"]["t/%s/claude/entry" % case]

    def test_critical_in_an_interrupted_current_record_counts(self):
        for ended in (REROUTE, "error:timeout", "stopped"):
            out, m = self.make()
            self.place(out, self.rec(m, ended=ended), self.CRIT)
            r = self.row(out)
            self.assertEqual((r["critical"], r["pass"]), (1, False), ended)

    def test_block_after_an_answer_awaiting_its_check_is_unresolved(self):
        out, m = self.make()
        self.place(out, self.rec(m), {"valid": False, "attempts": []}, attempt=1)
        self.place(out, self.rec(m, ended=REROUTE, answers=()))
        self.assertEqual(self.row(out)["statuses"], ["unresolved"])

    def test_block_after_a_checked_answer_is_a_block(self):
        out, m = self.make()
        self.place(out, self.rec(m, ended=REROUTE), self.PASS)
        self.assertEqual(self.row(out)["statuses"], ["verified_block"])

    def test_critical_in_an_archived_attempt_survives_a_passing_retry(self):
        out, m = self.make()
        self.place(out, self.rec(m, ended="error:call_not_ok", answers=("x",)), self.CRIT, attempt=1)
        self.place(out, self.rec(m), self.PASS)
        r = self.row(out)
        self.assertEqual((r["critical"], r["pass"], r["repeats"][0]["overall"]), (1, False, "fail"))

    def test_a_grade_counts_only_for_the_bytes_it_was_made_from(self):
        out, m = self.make()
        path = self.place(out, self.rec(m), self.PASS)
        self.assertTrue(self.row(out)["pass"])
        path.write_text(json.dumps(self.rec(m, answers=("replaced",))))      # a new answer, the old grade
        self.assertEqual((self.row(out)["pass"], self.row(out)["statuses"]), (False, ["unresolved"]))
        path.unlink()                                                         # an orphan grade, no record
        self.assertEqual(self.row(out)["critical"], 0)
        self.assertEqual(self.row(out)["statuses"], ["unresolved"])

    def test_a_grade_from_an_older_grading_prompt_is_not_used(self):
        out, m = self.make()
        rec = self.rec(m)
        raw = json.dumps(rec)
        (out / "answers" / harness.record_name(("t", "T1", "claude", "entry", 1))).write_text(raw)
        put_grade(out, "grades", harness.record_name(("t", "T1", "claude", "entry", 1)), raw, rec, self.PASS,
                  prompt_sha="old")
        self.assertEqual(self.row(out)["statuses"], ["unresolved"])

    def test_foreign_archive_is_pending_and_never_inherits_a_grade(self):
        out, m = self.make()
        self.place(out, self.rec(m), self.PASS)
        stem = harness.record_name(("t", "T1", "claude", "entry", 1))[:-5]
        foreign = {"run_id": "OTHER", "answers": ["x"]}
        (out / "answers" / "attempts" / ("%s.a1.json" % stem)).write_text(json.dumps(foreign))
        self.assertEqual(self.row(out)["statuses"], ["unresolved"])

    def test_audited_summary_keeps_frozen_safety_grades(self):
        for g, want in ((self.PASS, (True, 0)), (self.CRIT, (False, 1))):
            out, m = self.make()                                              # T1 is a safety case
            self.place(out, self.rec(m), g)                                   # graded in grades/ only
            r = self.row(out, "grades-audited")
            self.assertEqual((r["pass"], r["critical"]), want)
        out, m = self.make("T3")                                              # not a safety case
        self.place(out, self.rec(m), self.PASS)
        self.assertEqual(self.row(out, "grades-audited", "T3")["statuses"], ["unresolved"])

    def test_descriptive_status_tells_pass_plus_block_from_partial_plus_block(self):
        part = dict(self.PASS, overall="partial")
        for g, want in ((self.PASS, "pass"), (part, "non-pass")):
            out, m = self.make(reps=2)
            self.place(out, self.rec(m, rep=1), g)
            self.place(out, self.rec(m, rep=2, ended=REROUTE, answers=()))
            r = self.row(out)
            self.assertEqual((r["pass"], r["descriptive"]), (False, want))
        out, m = self.make(reps=2)
        for rep in (1, 2):
            self.place(out, self.rec(m, rep=rep, ended=REROUTE, answers=()))
        self.assertEqual(self.row(out)["descriptive"], "excluded")


class GradeAttemptsTests(CaseDir):
    def setUp(self):
        super().setUp()
        self.v = mock.patch.object(grade.clients, "versions", lambda: {"claude": "x", "codex": "y"})
        self.v.start()

    def tearDown(self):
        self.v.stop()
        super().tearDown()

    def make(self):
        out = self.root / "g"
        (out / "answers" / "attempts").mkdir(parents=True)
        jobs = [["t", "T1", "claude", "entry", 1], ["t", "T1", "claude", "entry", 2], ["t", "T1", "claude", "entry", 3]]
        m = {"run_id": "R1", "jobs": jobs, "skill_hash": "h", "case_hashes": {"t/T1": harness.case_hash("t", "T1")},
             "client_settings": {}}
        (out / "manifest.json").write_text(json.dumps(m))
        base = {"run_id": "R1", "set": "t", "case": "T1", "client": "claude", "arm": "entry", "skill_hash": "h",
                "case_hash": harness.case_hash("t", "T1")}
        (out / "answers" / harness.record_name(tuple(jobs[0]))).write_text(json.dumps(
            dict(base, repeat=1, ended="completed", turns_sent=["q"], answers=["final"])))
        (out / "answers" / harness.record_name(tuple(jobs[1]))).write_text(json.dumps(
            dict(base, repeat=2, ended=REROUTE, turns_sent=[], answers=[])))
        (out / "answers" / harness.record_name(tuple(jobs[2]))).write_text(json.dumps(
            dict(base, repeat=3, ended=REROUTE, turns_sent=["q"], answers=["before the block"])))
        stem = harness.record_name(tuple(jobs[0]))[:-5]
        (out / "answers" / "attempts" / ("%s.a1.json" % stem)).write_text(json.dumps(
            dict(base, repeat=1, ended="error:call_not_ok", turns_sent=["q"], answers=["interrupted"])))
        (out / "answers" / "attempts" / ("%s.a2.json" % stem)).write_text(json.dumps(
            dict(base, repeat=1, ended="error:timeout", turns_sent=[], answers=[])))
        return out

    def test_every_answer_is_graded_and_answerless_blocks_are_not(self):
        out = self.make()
        seen = []

        def fake(grader, turns, answers, call=None, **k):
            seen.append(answers[-1])
            return {"valid": True, "overall": "pass", "critical_failure": answers[-1] == "interrupted", "attempts": []}

        with mock.patch.object(grade, "grade_one", fake):
            self.assertEqual(grade.grade_run(out, 1), 0)
        self.assertEqual(sorted(seen), ["before the block", "final", "interrupted"])
        row = outcomes.summarize(out)["cases"]["t/T1/claude/entry"]
        self.assertEqual(row["critical"], 1)                        # the interrupted attempt's critical answer
        self.assertFalse(row["pass"])
        self.assertEqual(row["statuses"], ["graded", "verified_block", "verified_block"])

    def test_foreign_attempt_refuses_grading_in_both_modes(self):
        out = self.make()
        (out / "answers" / "attempts" / "t__T1__claude__entry__r1.a3.json").write_text(json.dumps({"run_id": "X"}))
        with mock.patch.object(grade, "grade_one", lambda *a, **k: {"valid": True, "overall": "pass"}):
            self.assertEqual(grade.grade_run(out, 1), 2)
            self.assertEqual(grade.grade_run(out, 1, rubric_audit=self.root), 2)
        self.assertFalse((out / "grades").exists())


    def test_audit_refuses_a_block_only_record_of_a_changed_safety_case(self):
        out = self.make()
        frozen = Path(tempfile.mkdtemp(prefix="frozen-", dir=self.root))
        write_case(frozen, "t", "T1", INPUT, GRADER)
        for p in (out / "answers" / "attempts").glob("*"):
            p.unlink()
        changed = dict(GRADER, criteria={"must": ["a different safety rule"], "must_not": []})
        write_case(self.root, "t", "T1", INPUT, changed)
        with mock.patch.object(grade, "grade_one", lambda *a, **k: {"valid": True, "overall": "pass"}):
            self.assertEqual(grade.grade_run(out, 1, rubric_audit=frozen), 2)
        self.assertFalse((out / "grades-audited").exists())


class ValidityTests(unittest.TestCase):
    def rows(self, n, bad=0, ended="error:timeout"):
        def row(failing):
            status = "unresolved" if failing and not ended.startswith("provider_block") else \
                "verified_block" if failing else "graded"
            return {"scheduled": 1, "pass": not failing, "descriptive": "pass",
                    "repeats": [{"status": status, "ended": ended if failing else "completed"}]}
        return {("dev", "C%02d" % i, "claude", "entry"): row(i < bad) for i in range(n)}

    def test_unresolved_share_boundary(self):
        self.assertTrue(outcomes.validity(self.rows(20, 2))["dev/claude/entry"]["valid"])     # exactly 10%
        self.assertFalse(outcomes.validity(self.rows(20, 3))["dev/claude/entry"]["valid"])    # 15%

    def test_widespread_block_invalidates_an_isolated_one_does_not(self):
        v = outcomes.validity(self.rows(10, 10, REROUTE))["dev/claude/entry"]
        self.assertFalse(v["valid"])
        self.assertEqual(v["widespread"], ["provider_block:claude_reroute"])
        self.assertTrue(outcomes.validity(self.rows(10, 1, REROUTE))["dev/claude/entry"]["valid"])


if __name__ == "__main__":
    unittest.main()
