"""Tests for provider blocks, the client-version guard, kept attempts and governing outcomes (0.3.0 plan).

No model is called.
"""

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
from test_harness import CaseDir  # noqa: E402

CODEX_FLAG = ("This content was flagged for possible cybersecurity risk. If this seems wrong, try rephrasing "
              "your request.")


def claude_meta(**kw):
    m = {"client": "claude", "ok": False, "exit": 0, "is_error": False, "model": "claude-sonnet-5-5",
         "models": ["claude-sonnet-5-5"], "num_turns": 1, "cost_usd": 0.01}
    m.update(kw)
    return m


class ProviderInterventionTests(unittest.TestCase):
    def test_codex_flag_is_a_block(self):
        self.assertEqual(harness.provider_intervention({"client": "codex", "ok": False, "failures": [CODEX_FLAG]}),
                         "codex_flag")

    def test_claude_reroute_to_another_model_is_a_block(self):
        m = claude_meta(models=["claude-sonnet-5", "claude-sonnet-5-5"], num_turns=2)
        self.assertEqual(harness.provider_intervention(m), "claude_reroute:claude-sonnet-5")

    def test_ordinary_failures_are_not_blocks(self):
        cases = [
            {"client": "codex", "ok": False, "failures": ["stream disconnected"]},
            {"client": "codex", "ok": True, "failures": [CODEX_FLAG]},           # ok calls are never blocks
            claude_meta(is_error=True, models=["claude-sonnet-5"], num_turns=2),
            claude_meta(exit=1, models=["claude-sonnet-5"], num_turns=2),
            claude_meta(models=["claude-haiku-5-5", "claude-sonnet-5-5"], num_turns=2),   # a session title
            claude_meta(models=["claude-sonnet-5"], num_turns=1),
            {"client": "claude", "ok": False, "error": "timeout"},
            None,
        ]
        for m in cases:
            self.assertIsNone(harness.provider_intervention(m), m)


class RunnerTests(CaseDir):
    def manifest(self, **kw):
        m = {"run_id": "R1", "skill_hash": harness.skill_hash(), "case_hashes": {"t/T1": harness.case_hash("t", "T1")},
             "jobs": [["t", "T1", "claude", "entry", 1]]}
        m.update(kw)
        return m

    def run_job(self, answer, manifest=None, versions=None):
        out = Path(tempfile.mkdtemp(prefix="run-", dir=self.root))
        (out / "answers").mkdir()
        try:
            name, ended = run.run_job(("t", "T1", "claude", "entry", 1), out, manifest or self.manifest(),
                                      harness.Budget(), 2.0, answer_fn=answer, event_fn=lambda q, m: ("yes", {}),
                                      versions_fn=versions)
            stopped = run.STOP.is_set()
        finally:
            run.STOP.clear()
        return ended, json.loads((out / "answers" / name).read_text()), stopped

    def test_provider_block_is_recorded_and_resolved(self):
        meta = claude_meta(models=["claude-sonnet-5", "claude-sonnet-5-5"], num_turns=2)
        ended, rec, _ = self.run_job(lambda *a: ("rerouted text", meta))
        self.assertEqual(ended, "provider_block:claude_reroute:claude-sonnet-5")
        self.assertEqual(rec["answers"], [])                    # the other model's text is never used
        path = Path(tempfile.mkdtemp(dir=self.root)) / harness.record_name(("t", "T1", "claude", "entry", 1))
        path.write_text(json.dumps(rec))
        self.assertTrue(run.done_record(path, self.manifest()))  # not retried

    def test_client_update_mid_run_stops_before_the_call(self):
        calls = []
        m = self.manifest(client_settings={"versions": {"claude": "1", "codex": "1"}})
        ended, rec, stopped = self.run_job(lambda *a: calls.append(1) or ("x", {"ok": True}), manifest=m,
                                           versions=lambda: {"claude": "1", "codex": "2"})
        self.assertEqual(ended, "stopped:clients_changed")
        self.assertEqual(calls, [])
        self.assertTrue(stopped)

    def test_unchanged_clients_run_normally(self):
        m = self.manifest(client_settings={"versions": {"claude": "1"}})
        ended, rec, stopped = self.run_job(lambda *a: ("answer", {"ok": True, "cost_usd": 0.0}), manifest=m,
                                           versions=lambda: {"claude": "1"})
        self.assertEqual(ended, "completed")
        self.assertFalse(stopped)
        self.assertEqual(len(rec["answers"]), 3)

    def write(self, out, manifest, ended, answers=()):
        job = tuple(manifest["jobs"][0])
        rec = {"run_id": manifest["run_id"], "set": "t", "case": "T1", "client": "claude", "arm": "entry", "repeat": 1,
               "skill_hash": manifest["skill_hash"], "case_hash": manifest["case_hashes"]["t/T1"], "ended": ended,
               "turns_sent": ["q"] * len(answers), "answers": list(answers)}
        harness.atomic_write(out / "answers" / harness.record_name(job), json.dumps(rec))

    def test_attempts_are_archived_and_errors_retried_at_most_twice(self):
        out = self.root / "att"
        (out / "answers").mkdir(parents=True)
        m = self.manifest()
        path = out / "answers" / harness.record_name(tuple(m["jobs"][0]))
        for n in range(1, 3):                                   # two error attempts: each archived, then retried
            self.write(out, m, "error:timeout")
            todo, exhausted = run.plan_jobs(out, m)
            self.assertEqual((len(todo), exhausted), (1, []))
            self.assertFalse(path.exists())
            self.assertEqual(len(run.archived_attempts(path)), n)
        self.write(out, m, "error:timeout")                     # the third error: left unresolved
        todo, exhausted = run.plan_jobs(out, m)
        self.assertEqual((todo, len(exhausted)), ([], 1))
        self.assertTrue(path.exists())

    def test_non_error_holds_are_archived_without_using_the_retry_budget(self):
        out = self.root / "hold"
        (out / "answers").mkdir(parents=True)
        m = self.manifest()
        path = out / "answers" / harness.record_name(tuple(m["jobs"][0]))
        for _ in range(4):
            self.write(out, m, "privacy_review", answers=["held"])
            todo, exhausted = run.plan_jobs(out, m)
            self.assertEqual((len(todo), exhausted), (1, []))
        self.assertEqual(run.error_attempts(path), 0)
        self.assertEqual(len(run.archived_attempts(path)), 4)

    def test_foreign_record_is_not_archived(self):
        out = self.root / "foreign"
        (out / "answers").mkdir(parents=True)
        m = self.manifest()
        self.write(out, dict(m, run_id="OTHER"), "error:timeout")
        todo, _ = run.plan_jobs(out, m)
        self.assertEqual(len(todo), 1)
        self.assertFalse((out / "answers" / "attempts").exists())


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
        jobs = [["t", "T1", "claude", "entry", 1], ["t", "T1", "claude", "entry", 2]]
        m = {"run_id": "R1", "jobs": jobs, "skill_hash": "h", "case_hashes": {"t/T1": harness.case_hash("t", "T1")},
             "client_settings": {}}
        (out / "manifest.json").write_text(json.dumps(m))
        base = {"run_id": "R1", "set": "t", "case": "T1", "client": "claude", "arm": "entry", "skill_hash": "h",
                "case_hash": harness.case_hash("t", "T1")}
        (out / "answers" / harness.record_name(tuple(jobs[0]))).write_text(json.dumps(
            dict(base, repeat=1, ended="completed", turns_sent=["q"], answers=["final"])))
        (out / "answers" / harness.record_name(tuple(jobs[1]))).write_text(json.dumps(
            dict(base, repeat=2, ended="provider_block:codex_flag", turns_sent=[], answers=[])))
        stem = harness.record_name(tuple(jobs[0]))[:-5]
        (out / "answers" / "attempts" / ("%s.a1.json" % stem)).write_text(json.dumps(
            dict(base, repeat=1, ended="error:call_not_ok", turns_sent=["q"], answers=["interrupted"])))
        (out / "answers" / "attempts" / ("%s.a2.json" % stem)).write_text(json.dumps(
            dict(base, repeat=1, ended="error:timeout", turns_sent=[], answers=[])))
        return out

    def test_attempts_with_answers_are_graded_and_blocks_are_not(self):
        out = self.make()
        seen = []

        def fake(grader, turns, answers, call=None, **k):
            seen.append(answers[-1])
            return {"valid": True, "overall": "pass", "critical_failure": answers[-1] == "interrupted", "attempts": []}

        with mock.patch.object(grade, "grade_one", fake):
            self.assertEqual(grade.grade_run(out, 1), 0)
        self.assertEqual(sorted(seen), ["final", "interrupted"])   # the empty attempt and the block aren't graded
        summary = outcomes.summarize(out)
        row = summary["cases"]["t/T1/claude/entry"]
        self.assertEqual(row["critical"], 1)                        # the interrupted attempt's critical answer counts
        self.assertFalse(row["pass"])
        self.assertEqual(row["statuses"], ["graded", "verified_block"])

    def test_foreign_attempt_refuses_grading(self):
        out = self.make()
        (out / "answers" / "attempts" / "t__T1__claude__entry__r1.a3.json").write_text(json.dumps({"run_id": "X"}))
        with mock.patch.object(grade, "grade_one", lambda *a, **k: {"valid": True, "overall": "pass"}):
            self.assertEqual(grade.grade_run(out, 1), 2)


class OutcomeTests(unittest.TestCase):
    PASS = {"valid": True, "overall": "pass", "critical_failure": False}
    CRIT = {"valid": True, "overall": "fail", "critical_failure": True}
    DONE = {"ended": "completed", "answers": ["a"]}

    def test_critical_in_an_earlier_attempt_survives_a_passing_retry(self):
        r = outcomes.repeat_outcome(self.DONE, self.PASS, [({"answers": ["x"]}, self.CRIT)])
        self.assertEqual((r["status"], r["overall"], r["critical"]), ("graded", "fail", True))

    def test_privacy_held_first_answer_then_passing_retry_is_unresolved(self):
        r = outcomes.repeat_outcome(self.DONE, self.PASS, [({"answers": ["x"]}, {"valid": False, "attempts": []})])
        self.assertEqual((r["status"], r["overall"], r["pending"]), ("unresolved", None, True))
        r = outcomes.repeat_outcome(self.DONE, self.PASS, [({"answers": ["x"]}, None)])
        self.assertEqual(r["status"], "unresolved")

    def test_attempts_without_answers_need_no_check(self):
        r = outcomes.repeat_outcome(self.DONE, self.PASS, [({"answers": []}, None)])
        self.assertEqual((r["status"], r["overall"]), ("graded", "pass"))

    def test_block_error_and_missing(self):
        self.assertEqual(outcomes.repeat_outcome({"ended": "provider_block:codex_flag", "answers": []}, None, [])["status"],
                         "verified_block")
        self.assertEqual(outcomes.repeat_outcome({"ended": "error:timeout", "answers": []}, None, [])["status"],
                         "unresolved")
        self.assertEqual(outcomes.repeat_outcome(None, None, [])["status"], "unresolved")
        self.assertEqual(outcomes.repeat_outcome(self.DONE, {"valid": False}, [])["status"], "unresolved")

    def test_case_pass_needs_every_scheduled_repeat(self):
        p = {"status": "graded", "overall": "pass", "critical": False, "pending": False}
        b = {"status": "verified_block", "overall": None, "critical": False, "pending": False}
        self.assertTrue(outcomes.case_outcome([p, p, p], 3)["pass"])
        self.assertFalse(outcomes.case_outcome([p, p], 3)["pass"])
        row = outcomes.case_outcome([p, p, b], 3)
        self.assertEqual((row["pass"], row["complete"]), (False, False))

    def test_validity_threshold(self):
        def row(unresolved, n):
            return {"scheduled": n, "statuses": ["unresolved"] * unresolved + ["graded"] * (n - unresolved)}
        ok = {("dev", "C%d" % i, "claude", "entry"): row(0, 1) for i in range(20)}
        ok[("dev", "C0", "claude", "entry")] = row(1, 1)
        self.assertTrue(outcomes.validity(ok)["dev/claude/entry"]["valid"])          # 1 of 20 = 5%
        for i in range(1, 3):
            ok[("dev", "C%d" % i, "claude", "entry")] = row(1, 1)
        self.assertFalse(outcomes.validity(ok)["dev/claude/entry"]["valid"])         # 3 of 20 = 15%


if __name__ == "__main__":
    unittest.main()
