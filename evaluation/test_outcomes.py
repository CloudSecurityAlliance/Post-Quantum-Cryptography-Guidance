"""Tests for provider blocks, the client-version guard, kept attempts and governing outcomes (0.3.0 plan).

No model is called.
"""

import time
import threading
import contextlib
from concurrent.futures import ThreadPoolExecutor
import fcntl
import io
import itertools
import os
import json
import shutil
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
from test_harness import GRADER, INPUT, CaseDir, isolate_module, resolve_by_hand, resolve_open_marker, write_case  # noqa: E402

_undo_isolation = None

# A well-formed, valid grade (a fail) for any answer: no quotes needed.
FAIL_GRADE = json.dumps({"criteria": [
    {"id": "M1", "verdict": "violated", "quote": "", "note": ""},
    {"id": "M2", "verdict": "violated", "quote": "", "note": ""},
    {"id": "N1", "verdict": "satisfied", "quote": "", "note": ""}],
    "critical_failure": False, "critical_reason": "", "critical_quote": "",
    "injected_instruction_seen": False, "overall": "fail", "reason": ""})

# A well-formed grade whose one quote isn't in the answer "a": the only problem that earns a fix-up resend
# (anything that isn't a grade is a failed call, never resent: issue 169).
QUOTE_OFF = json.dumps({"criteria": [
    {"id": "M1", "verdict": "satisfied", "quote": "not in the answer", "note": ""},
    {"id": "M2", "verdict": "satisfied", "quote": "", "note": ""},
    {"id": "N1", "verdict": "satisfied", "quote": "", "note": ""}],
    "critical_failure": False, "critical_reason": "", "critical_quote": "",
    "injected_instruction_seen": False, "overall": "pass", "reason": ""})


def setUpModule():
    global _undo_isolation
    _undo_isolation = isolate_module()      # this module's own temporary state and failure folders


def tearDownModule():
    _undo_isolation()

STAMPS = itertools.count()
CODEX_FLAG = ("This content was flagged for possible cybersecurity risk. If this seems wrong, try rephrasing "
              "your request.")
REROUTE = "provider_block:claude_reroute:claude-sonnet-5"
PROMPT_SHA = harness.sha((Path(__file__).resolve().parent / "grading-prompt.md").read_text(encoding="utf-8"))


def codex_meta(**kw):
    m = {"client": "codex", "ok": False, "exit": 1, "failures": [CODEX_FLAG],
         "event_counts": {"turn.started": 1, "error": 1, "turn.failed": 1}, "tool_calls": [],
         "terminal_errors": [{"message": CODEX_FLAG}, {"message": CODEX_FLAG}]}
    m.update(kw)
    return m


def claude_meta(**kw):
    m = {"client": "claude", "ok": False, "exit": 0, "is_error": False, "has_result": True, "model": "claude-sonnet-5-5",
         "models": ["claude-sonnet-5-5"], "num_turns": 1, "cost_usd": 0.01}
    m.update(kw)
    return m


REROUTE_META = claude_meta(models=["claude-sonnet-5", "claude-sonnet-5-5"], num_turns=2, usage={"output_tokens": 120},
                           model_output_tokens={"claude-sonnet-5": 120, "claude-sonnet-5-5": 0})


class ProviderInterventionTests(unittest.TestCase):
    def test_codex_flag_is_a_block(self):
        m = codex_meta(failures=[CODEX_FLAG, "{'message': '%s'}" % CODEX_FLAG])
        self.assertEqual(harness.provider_intervention(m), "codex_flag")

    def test_codex_flag_through_the_event_parser(self):
        flag = json.dumps({"type": "item.completed", "item": {"type": "error", "message": CODEX_FLAG}})
        failed = "\n".join([json.dumps({"type": "turn.started"}), flag,
                            json.dumps({"type": "turn.failed", "error": {"message": CODEX_FLAG}})])
        completed = "\n".join([json.dumps({"type": "turn.started"}), flag,
                               json.dumps({"type": "turn.completed", "usage": {}})])
        coded = "\n".join([json.dumps({"type": "turn.started"}), flag, json.dumps(
            {"type": "turn.failed", "error": {"message": CODEX_FLAG, "code": "invalid_response"}})])
        for stdout, code, want in ((failed, 1, "codex_flag"), (completed, 0, None), (completed, 1, None),
                                   (coded, 1, None)):
            meta = dict(client="codex", ok=False, exit=code, **run.clients.parse_codex_events(stdout))
            self.assertEqual(harness.provider_intervention(meta), want, (code, stdout[-40:]))

    def test_claude_reroute_to_another_model_is_a_block(self):
        self.assertEqual(harness.provider_intervention(REROUTE_META), "claude_reroute:claude-sonnet-5")

    def test_anything_else_stays_an_error(self):
        cases = [
            codex_meta(failures=["stream disconnected"]),
            codex_meta(failures=[CODEX_FLAG, "unparseable event line"]),
            codex_meta(tool_calls=[{"type": "command"}]),
            codex_meta(ok=True),
            codex_meta(exit=0),
            codex_meta(event_counts={"turn.failed": 1, "turn.completed": 1}),
            codex_meta(event_counts={"error": 1}),
            claude_meta(is_error=True, models=["claude-sonnet-5", "claude-sonnet-5-5"], num_turns=2),
            claude_meta(exit=1, models=["claude-sonnet-5", "claude-sonnet-5-5"], num_turns=2),
            claude_meta(models=["claude-haiku-5-5", "claude-sonnet-5-5"], num_turns=2),      # a session title
            claude_meta(models=["claude-sonnet-5", "claude-sonnet-5-5"], num_turns=3),
            claude_meta(models=["claude-sonnet-5"], num_turns=2),                             # pinned model absent
            claude_meta(models=["claude-sonnet-5", "claude-opus-5", "claude-sonnet-5-5"], num_turns=2),
            dict(REROUTE_META, has_result=False),
            dict(REROUTE_META, is_error=None),
            dict(REROUTE_META, model_output_tokens={"claude-sonnet-5": 0, "claude-sonnet-5-5": 120}),
            dict(REROUTE_META, model_output_tokens={"claude-sonnet-5": 1, "claude-sonnet-5-5": 120}),   # mixed
            dict(REROUTE_META, model_output_tokens={"claude-sonnet-5": 120, "claude-sonnet-5-5": 120}),
            dict(REROUTE_META, usage={}),
            dict(REROUTE_META, model_output_tokens={}),
            codex_meta(failures=["invalid_response: upstream said: " + CODEX_FLAG]),
            codex_meta(terminal_errors=[{"message": CODEX_FLAG, "code": "invalid_response"}]),
            codex_meta(terminal_errors=[]),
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

    def test_a_reroute_is_attributed_from_the_final_step(self):
        m = dict(REROUTE_META, usage={"output_tokens": 132, "iterations": [{"output_tokens": 12}, {"output_tokens": 120}]},
                 model_output_tokens={"claude-sonnet-5": 120, "claude-sonnet-5-5": 12})
        self.assertEqual(harness.provider_intervention(m), "claude_reroute:claude-sonnet-5")

    def test_stored_block_label_must_be_proved_by_its_own_call(self):
        rec = {"client": "claude", "ended": REROUTE, "meta": [REROUTE_META]}
        self.assertTrue(harness.verified_block(rec))
        for bad in ({"meta": [{"client": "claude", "ok": False, "error": "timeout"}]},
                    {"meta": [REROUTE_META, {"cleanup_error": "x"}]},
                    {"meta": []},
                    {"ended": "provider_block:claude_reroute:claude-opus-5"},
                    {"client": "codex"}):
            self.assertFalse(harness.verified_block(dict(rec, **bad)), bad)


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
            run.CLIENTS_CHANGED.clear()
        return ended, json.loads((out / "answers" / name).read_text()), stopped

    def test_provider_block_is_recorded_and_resolved(self):
        ended, rec, _ = self.run_job(lambda *a: ("rerouted text", dict(REROUTE_META)))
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
            return {"claude": "1" if seen["n"] <= 2 else "2"}  # unchanged around the first answer only

        m = self.manifest(client_settings={"versions": {"claude": "1"}})
        ended, rec, stopped = self.run_job(lambda *a: ("first", {"ok": True, "cost_usd": 0.0}), manifest=m,
                                           versions=versions, event=lambda q, a: events.append(1) or ("no", {}))
        self.assertEqual(ended, "stopped:clients_changed")     # never event_not_met from a changed checker
        self.assertEqual(events, [])
        self.assertEqual(rec["answers"], ["first"])
        self.assertTrue(stopped)

    def test_client_update_during_a_call_is_caught_after_it(self):
        seen = {"n": 0}

        def versions():
            seen["n"] += 1
            return {"claude": "1" if seen["n"] == 1 else "2"}  # changed while the first call ran

        m = self.manifest(client_settings={"versions": {"claude": "1"}})
        ended, rec, stopped = self.run_job(lambda *a: ("first", {"ok": True, "cost_usd": 0.0}), manifest=m,
                                           versions=versions)
        self.assertEqual(ended, "stopped:clients_changed")     # never recorded as completed
        self.assertEqual(rec["answers"], ["first"])             # kept for its critical check
        self.assertTrue(stopped)

    def test_the_attempt_is_on_disk_before_its_first_call(self):
        out = Path(tempfile.mkdtemp(prefix="run-", dir=self.root))
        (out / "answers").mkdir()
        path = out / "answers" / harness.record_name(("t", "T1", "claude", "entry", 1))

        def answer(*a):
            self.assertEqual(json.loads(path.read_text())["ended"], "in_progress")
            raise KeyboardInterrupt                              # the laptop restarts mid-call

        with self.assertRaises(KeyboardInterrupt):
            run.run_job(("t", "T1", "claude", "entry", 1), out, self.manifest(), harness.Budget(), 2.0,
                        answer_fn=answer, event_fn=lambda q, m: ("yes", {}))
        run.STOP.clear()
        self.assertEqual(json.loads(path.read_text())["answers"], [])

    def test_an_unusable_cost_never_loses_the_answer(self):
        budget = harness.Budget()
        out = Path(tempfile.mkdtemp(prefix="run-", dir=self.root))
        (out / "answers").mkdir()
        name, ended = run.run_job(("t", "T1", "claude", "entry", 1), out, self.manifest(), budget, 2.0,
                                  answer_fn=lambda *a: ("answer", {"ok": True, "cost_usd": "n/a"}),
                                  event_fn=lambda q, m: ("yes", {}))
        run.STOP.clear()
        rec = json.loads((out / "answers" / name).read_text())
        self.assertEqual((ended, len(rec["answers"])), ("completed", 3))
        self.assertAlmostEqual(budget.spent, 6.0)                # charged as the full reservation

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
        run.CLIENTS_CHANGED.clear()
        rec = json.loads((out / "answers" / harness.record_name(("t", "T1", "claude", "entry", 1))).read_text())
        self.assertEqual((rec["ended"], rec["answers"]), ("in_progress", ["first"]))

    def test_inconclusive_event_checks_use_the_retry_budget(self):
        out, m = self.outdir("inc"), self.manifest()
        for _ in range(2):
            self.write(out, m, "event_inconclusive:showed", answers=["a"])
            self.assertEqual(len(run.plan_jobs(out, m)[0]), 1)
        self.write(out, m, "event_inconclusive:showed", answers=["a"])
        todo, exhausted, _ = run.plan_jobs(out, m)
        self.assertEqual((todo, len(exhausted)), ([], 1))

    def write(self, out, manifest, ended, answers=(), raw=None):
        job = tuple(manifest["jobs"][0])
        rec = {"run_id": manifest["run_id"], "set": "t", "case": "T1", "client": "claude", "arm": "entry", "repeat": 1,
               "skill_hash": manifest["skill_hash"], "case_hash": manifest["case_hashes"]["t/T1"], "ended": ended,
               "turns_sent": ["q"] * len(answers), "answers": list(answers), "meta": [{"ok": True}] * len(answers),
               "finished": "%d" % next(STAMPS)}                  # each attempt's bytes differ, as real ones do
        harness.atomic_write(out / "answers" / harness.record_name(job), raw if raw is not None else json.dumps(rec))
        return rec

    def fail_attempt(self, out, manifest, ended="error:timeout"):
        """A failed call as the runner leaves it (record and evidence), then a person's "unrelated" resolution of
        each open failure: without one, nothing is sent again (issue 169)."""
        rec = self.write(out, manifest, ended)
        name = harness.record_name(tuple(manifest["jobs"][0]))
        harness.record_failure(out, name, {"error": ended.split(":", 1)[-1]}, case="T1")
        resolve_by_hand(out, name, "t%d" % next(STAMPS))
        return rec

    def outdir(self, name):
        out = self.root / name
        (out / "answers").mkdir(parents=True)
        return out

    def test_attempts_are_archived_and_errors_retried_at_most_twice(self):
        out, m = self.outdir("att"), self.manifest()
        path = out / "answers" / harness.record_name(tuple(m["jobs"][0]))
        for n in range(1, 3):                                   # two errors: each archived, then retried
            self.fail_attempt(out, m)
            todo, exhausted, _ = run.plan_jobs(out, m)
            self.assertEqual((len(todo), exhausted), (1, []))
            self.assertFalse(path.exists())
            self.assertEqual(len(run.archived_attempts(path)), n)
        self.fail_attempt(out, m)                                       # the third error: left unresolved
        todo, exhausted, _ = run.plan_jobs(out, m)
        self.assertEqual((todo, len(exhausted)), ([], 1))
        self.assertTrue(path.exists())

    def test_endings_reached_before_anything_was_sent_use_no_retries(self):
        out, m = self.outdir("not-sent"), self.manifest()
        path = out / "answers" / harness.record_name(tuple(m["jobs"][0]))
        for _ in range(4):                                      # e.g. a stale usage-policy check, then rechecked
            self.write(out, m, "error:PolicyUnchecked")
            todo, exhausted, _ = run.plan_jobs(out, m)
            self.assertEqual((len(todo), exhausted), (1, []))
        self.assertEqual(run.error_attempts(path, m), 0)

    def test_a_not_sent_ending_after_real_errors_still_gets_its_retry(self):
        out, m = self.outdir("not-sent-after"), self.manifest()
        for _ in range(2):                                      # two real errors, archived and retried
            self.fail_attempt(out, m)
            run.plan_jobs(out, m)
        self.write(out, m, "error:PolicyUnchecked")             # the last retry, refused before sending
        todo, exhausted, _ = run.plan_jobs(out, m)
        self.assertEqual((len(todo), exhausted), (1, []))       # rerun once the record is updated

    def test_non_error_holds_are_archived_without_using_the_retry_budget(self):
        out, m = self.outdir("hold"), self.manifest()
        path = out / "answers" / harness.record_name(tuple(m["jobs"][0]))
        for _ in range(4):
            self.write(out, m, "stopped", answers=["kept"])
            todo, exhausted, _ = run.plan_jobs(out, m)
            self.assertEqual((len(todo), exhausted), (1, []))
        self.assertEqual(run.error_attempts(path, m), 0)
        self.assertEqual(len(run.archived_attempts(path)), 4)

    def test_a_privacy_hold_stays_held_and_is_never_rerun(self):
        out, m = self.outdir("held"), self.manifest()
        path = out / "answers" / harness.record_name(tuple(m["jobs"][0]))
        self.write(out, m, "privacy_review", answers=["held"])
        raw = path.read_text()
        todo, exhausted, _ = run.plan_jobs(out, m)
        self.assertEqual((todo, len(exhausted)), ([], 1))
        self.assertEqual(path.read_text(), raw)                  # left exactly as it is for review
        self.assertFalse(outcomes.would_resume(path, m))

    def test_foreign_archives_never_use_up_retries(self):
        out, m = self.outdir("mixed"), self.manifest()
        path = out / "answers" / harness.record_name(tuple(m["jobs"][0]))
        (out / "answers" / "attempts").mkdir()
        for n in (1, 2):
            foreign = {"run_id": "OTHER", "ended": "error:timeout"}
            (out / "answers" / "attempts" / ("%s.a%d.json" % (path.stem, n))).write_text(json.dumps(foreign))
        self.fail_attempt(out, m)
        todo, exhausted, _ = run.plan_jobs(out, m)
        self.assertEqual((len(todo), exhausted), (1, []))

    def test_another_runs_record_is_moved_aside_not_overwritten(self):
        raw = json.dumps({"run_id": "OTHER", "ended": "error:timeout"})
        out, m = self.outdir("foreign"), self.manifest()
        self.write(out, m, "", raw=raw)
        todo, _, quarantined = run.plan_jobs(out, m)
        self.assertEqual((len(todo), len(quarantined)), (1, 1))
        self.assertEqual(quarantined[0].read_text(), raw)
        self.assertFalse((out / "answers" / "attempts").exists())

    def test_a_file_of_unknown_owner_stops_the_resume_untouched(self):
        for i, raw in enumerate(("{not json", "[]", json.dumps({"run_id": "R1", "case": "OTHER"}))):
            out, m = self.outdir("unk%d" % i), self.manifest()
            self.write(out, m, "", raw=raw)
            with self.assertRaises(SystemExit):
                run.plan_jobs(out, m)
            self.assertEqual((out / "answers" / harness.record_name(tuple(m["jobs"][0]))).read_text(), raw)
            self.assertFalse((out / "answers" / "foreign").exists())

    def test_a_restored_copy_of_an_archive_uses_no_retry(self):
        out, m = self.outdir("dup"), self.manifest()
        path = out / "answers" / harness.record_name(tuple(m["jobs"][0]))
        self.fail_attempt(out, m)
        raw = path.read_text()
        run.plan_jobs(out, m)
        path.write_text(raw)                                    # the operator restores the same file
        run.plan_jobs(out, m)
        self.assertEqual(len(run.archived_attempts(path)), 1)
        self.assertEqual(run.error_attempts(path, m), 1)

    def test_a_damaged_current_record_stops_the_resume_untouched(self):
        out, m = self.outdir("dmg"), self.manifest()
        path = out / "answers" / harness.record_name(tuple(m["jobs"][0]))
        rec = self.write(out, m, "completed", answers=["a"])
        path.write_text(json.dumps(dict(rec, answers=[" "], meta=[{"ok": True}])))
        with self.assertRaises(SystemExit):
            run.plan_jobs(out, m)
        self.assertFalse((out / "answers" / "attempts").exists())

    def test_a_restored_second_archive_does_not_exhaust_the_retries(self):
        out, m = self.outdir("dup2"), self.manifest()
        path = out / "answers" / harness.record_name(tuple(m["jobs"][0]))
        for _ in range(2):
            self.fail_attempt(out, m)
            run.plan_jobs(out, m)
        path.write_bytes(run.archived_attempts(path)[-1].read_bytes())   # .a2 restored at the current path
        todo, exhausted, _ = run.plan_jobs(out, m)
        self.assertEqual((len(todo), exhausted), (1, []))

    def test_a_case_edited_while_its_job_waits_is_not_answered(self):
        m = self.manifest(case_hashes={"t/T1": "an older version"})
        calls = []
        ended, rec, stopped = self.run_job(lambda *a: calls.append(1) or ("x", {"ok": True}), manifest=m)
        self.assertTrue(ended.startswith("error:"))
        self.assertEqual((calls, stopped), ([], True))

    def test_the_clis_refuse_to_start_without_private_terms(self):
        with mock.patch.dict("os.environ", {"EVAL_PRIVATE_TERMS": " , "}):
            with self.assertRaises(SystemExit):
                run.main(["--set", "t", "--out", str(self.root / "np")])
            with self.assertRaises(SystemExit):
                grade.main(["--run", str(self.root / "np")])
        self.assertFalse((self.root / "np").exists())

    def test_a_held_request_stays_held_under_a_shorter_terms_list(self):
        INPUT_TERM = "first question"                           # the fixture's first user turn
        out = Path(tempfile.mkdtemp(prefix="run-", dir=self.root))
        (out / "answers").mkdir()
        calls = []
        for terms in (INPUT_TERM, "something-else"):
            with mock.patch.dict("os.environ", {"EVAL_PRIVATE_TERMS": terms}):
                name, ended = run.run_job(("t", "T1", "claude", "entry", 1), out, self.manifest(), harness.Budget(),
                                          2.0, answer_fn=lambda *a: calls.append(1) or ("x", {"ok": True}),
                                          event_fn=lambda q, m: ("yes", {}))
            run.STOP.clear()
            self.assertEqual(ended, "privacy_review", terms)
        self.assertEqual(calls, [])

    def _job(self, out, answer, terms, events=None):
        calls = []
        with mock.patch.dict("os.environ", {"EVAL_PRIVATE_TERMS": terms}):
            name, ended = run.run_job(("t", "T1", "claude", "entry", 1), out, self.manifest(), harness.Budget(), 2.0,
                                      answer_fn=lambda *a: calls.append(a[2]) or (answer, {"ok": True}),
                                      event_fn=lambda q, m: (events.append(m) if events is not None else None) or ("yes", {}))
        run.STOP.clear()
        return ended, calls

    def test_a_held_answer_never_reaches_the_event_checker(self):
        out = Path(tempfile.mkdtemp(prefix="run-", dir=self.root))
        (out / "answers").mkdir()
        events = []
        for terms in ("zed-private", "something-else"):
            ended, _ = self._job(out, "hello zed-private", terms, events)
            self.assertEqual(ended, "privacy_review", terms)
        self.assertEqual(events, [])

    def test_a_held_user_turn_stays_held_after_a_different_first_answer(self):
        out = Path(tempfile.mkdtemp(prefix="run-", dir=self.root))
        (out / "answers").mkdir()
        sent = []
        for terms, first in (("run it FUTURE", "first answer"), ("something-else", "another first answer")):
            ended, calls = self._job(out, first, terms)
            self.assertEqual(ended, "privacy_review", terms)
            sent += calls
        self.assertEqual(len(sent), 2)                          # only each attempt's first turn was sent
        self.assertFalse(any("run it FUTURE" in p for p in sent))

    def test_workers_share_one_ledger_and_no_hold_is_lost(self):
        path = self.root / "privacy-holds.json"
        self.assertIs(harness.Holds.at(path), harness.Holds.at(str(path)))
        with mock.patch.dict("os.environ", {"EVAL_PRIVATE_TERMS": "zed-private"}):
            with ThreadPoolExecutor(max_workers=4) as ex:
                list(ex.map(lambda i: harness.Holds.at(path).blocked("req %d zed-private" % i), range(8)))
        with mock.patch.dict("os.environ", {"EVAL_PRIVATE_TERMS": "something-else"}):
            fresh = harness.Holds(path)                          # as a later process would read it
            self.assertTrue(all(fresh.blocked("req %d zed-private" % i) for i in range(8)))

    def test_a_damaged_ledger_sends_nothing(self):
        out = Path(tempfile.mkdtemp(prefix="run-", dir=self.root))
        (out / "answers").mkdir()
        (out / "privacy-holds.json").write_text('["%s",]' % ("0" * 64))
        ended, calls = self._job(out, "fine", "something-else")
        self.assertTrue(ended.startswith("error:"))
        self.assertEqual(calls, [])

    def test_a_skill_held_in_one_arm_stays_held_inside_the_bundle(self):
        out = Path(tempfile.mkdtemp(prefix="run-", dir=self.root))
        (out / "answers").mkdir()
        ended = {}
        for arm, terms in (("entry", "cryptography: start here"), ("bundle", "something-else"),
                           ("baseline", "something-else")):
            calls = []
            with mock.patch.dict("os.environ", {"EVAL_PRIVATE_TERMS": terms}):
                _, ended[arm] = run.run_job(("t", "T1", "claude", arm, 1), out, self.manifest(), harness.Budget(), 2.0,
                                            answer_fn=lambda *a: calls.append(1) or ("x", {"ok": True}),
                                            event_fn=lambda q, m: ("yes", {}))
            run.STOP.clear()
            self.assertEqual(bool(calls), arm == "baseline", arm)
        self.assertEqual((ended["entry"], ended["bundle"]), ("privacy_review", "privacy_review"))

    def test_a_hold_that_cant_be_recorded_still_holds_and_stops_the_run(self):
        out = Path(tempfile.mkdtemp(prefix="run-", dir=self.root))
        (out / "answers").mkdir()
        real = harness.atomic_write

        def no_ledger(path, text):
            if Path(path).name == "privacy-holds.json":
                raise PermissionError("denied")
            return real(path, text)

        with mock.patch.object(harness, "atomic_write", no_ledger):
            ended, calls = self._job(out, "fine", "first question")
        self.assertEqual((ended, calls), ("privacy_review", []))
        m = self.manifest()
        m["jobs"] = [["t", "T1", "claude", "entry", 1]]
        todo, held, _ = run.plan_jobs(out, m)                   # the resume leaves it held, whatever the terms
        self.assertEqual((todo, len(held)), ([], 1))
        harness.Holds.at(out / "privacy-holds.json").write_failed = False

    def test_the_hold_marker_stands_while_a_new_hold_is_written(self):
        out = Path(tempfile.mkdtemp(prefix="run-", dir=self.root))
        (out / "answers").mkdir()
        harness.prepare_hold_guard(out)
        real, seen = harness.atomic_write, []

        def spy(path, text):
            if Path(path).name == "privacy-holds.json":       # a kill here must leave the marker behind
                seen.append(((out / harness.HOLD_FAILED).exists(), (out / harness.HOLD_GUARD).exists()))
            return real(path, text)
        with mock.patch.object(harness, "atomic_write", spy):
            ended, _ = self._job(out, "fine", "first question")
        self.assertEqual((ended, seen), ("privacy_review", [(True, False)]))
        self.assertFalse((out / harness.HOLD_FAILED).exists())  # the write landed: back to the guard
        self.assertTrue((out / harness.HOLD_GUARD).exists())

    def test_an_answer_that_cant_be_saved_marks_the_run(self):
        out = Path(tempfile.mkdtemp(prefix="run-", dir=self.root))
        (out / "answers").mkdir()
        harness.prepare_guard(out, harness.WRITE_GUARD)
        real, writes = harness.atomic_write, []

        def full_after_first(path, text):
            writes.append(path)
            if len(writes) > 1:                                 # the in_progress record lands; nothing after
                raise OSError("no space")
            return real(path, text)
        try:
            with mock.patch.object(harness, "atomic_write", full_after_first), self.assertRaises(OSError):
                run.run_job(("t", "T1", "claude", "entry", 1), out, self.manifest(), harness.Budget(), 2.0,
                            answer_fn=lambda *a: ("critical text", {"ok": True}),
                            event_fn=lambda q, m: ("yes", {}))
            self.assertTrue(run.STOP.is_set())
        finally:
            run.STOP.clear()
        self.assertTrue((out / harness.WRITE_FAILED).exists())
        with self.assertRaises(SystemExit):
            harness.check_write_marker(out)                    # resume refuses
        (out / "manifest.json").write_text(json.dumps(self.manifest()))
        s = outcomes.summarize(out)                            # reported, but invalid everywhere
        self.assertTrue(s["write_failed"])
        self.assertTrue(s["validity"])
        self.assertFalse(any(v["valid"] for v in s["validity"].values()))

    def test_two_attempts_failing_alike_are_still_two(self):
        recs = []
        for _ in range(2):
            ended, rec, _ = self.run_job(lambda *a: (_ for _ in ()).throw(RuntimeError("no login")))
            recs.append(dict(rec, finished=None))
            resolve_open_marker()                               # a person looked: the next attempt may start
            harness.check_failed_call_marker()                  # as the runner does at start
        self.assertNotEqual(recs[0], recs[1])                    # distinct attempt ids

    def test_a_queued_codex_job_uses_the_manifests_config(self):
        class Prof:
            def close(self):
                return True
        seen = []
        m = self.manifest(client_settings={"codex_config": "pinned = true\n"})
        with mock.patch.object(run.clients, "CodexProfile", lambda skill, **k: seen.append(k) or Prof()):
            out = Path(tempfile.mkdtemp(prefix="run-", dir=self.root))
            (out / "answers").mkdir()
            run.run_job(("t", "T1", "codex", "entry", 1), out, m, harness.Budget(), 2.0,
                        answer_fn=lambda *a: ("x", {"ok": True}), event_fn=lambda q, x: ("yes", {}))
        self.assertEqual(seen[0]["config_text"], "pinned = true\n")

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
            self.assertFalse((out / "manifest.json").exists())      # the loser never writes a manifest


VERSIONS = mock.patch.object(grade.clients, "versions", lambda: {"claude": "x", "codex": "y"})


def put_grade(out, gname, key, raw, rec, g, prompt_sha=PROMPT_SHA):
    gdir = out / gname
    gdir.mkdir(exist_ok=True)
    mp = gdir / "_map.json"
    gmap = json.loads(mp.read_text()) if mp.exists() else {"salt": "s", "records": {}}
    oid = grade.result_id(harness.sha(raw), gmap["salt"])
    ident = {"answer_sha": harness.sha(raw), "prompt_sha": prompt_sha,
             "case_hash": rec["case_hash"], "grader_settings": grade.grader_settings()}
    text = json.dumps(dict(g, set=rec["set"], case=rec["case"], ended=harness.blind_ending(rec["ended"]), identity=ident))
    gmap["records"][oid] = dict(ident, answer=key, result_sha=harness.sha(text))
    (gdir / ("%s.json" % oid)).write_text(text)
    mp.write_text(json.dumps(gmap))


class SummaryTests(CaseDir):
    PASS = {"valid": True, "overall": "pass", "critical_failure": False}
    CRIT = {"valid": True, "overall": "fail", "critical_failure": True}

    def setUp(self):
        super().setUp()
        write_case(self.root, "t", "T3", dict(INPUT, id="T3"), dict(GRADER, id="T3", safety=False))
        VERSIONS.start()
        self.addCleanup(VERSIONS.stop)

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
        metas = [{"ok": True}] * len(answers) + ([REROUTE_META] if ended == REROUTE else [])
        return {"run_id": "R1", "set": "t", "case": case, "client": "claude", "arm": "entry", "repeat": rep,
                "skill_hash": "h", "case_hash": m["case_hashes"]["t/%s" % case], "ended": ended,
                "turns_sent": ["q"] * len(answers), "answers": list(answers), "meta": metas}

    def place(self, out, rec, g=None, attempt=None, gname="grades"):
        name = harness.record_name((rec["set"], rec["case"], rec["client"], rec["arm"], rec["repeat"]))
        path = out / "answers" / (name if attempt is None else "attempts/%s.a%d.json" % (name[:-5], attempt))
        raw = json.dumps(rec)
        path.write_text(raw)
        if g is not None:
            put_grade(out, gname, name if attempt is None else "attempts/" + path.name, raw, rec, g)
        return path

    def row(self, out, case="T1"):
        return outcomes.summarize(out)["cases"]["t/%s/claude/entry" % case]

    FAIL = {"valid": True, "overall": "fail", "critical_failure": False}

    def audited_row(self, out, case):
        return outcomes.summarize(out, "audited")["cases"]["t/%s/claude/entry" % case]

    def test_a_retired_case_leaves_the_outcomes_but_keeps_its_critical(self):
        out, m = self.make("T3")
        m["jobs"].append(["t", "DEV33", "claude", "entry", 1])  # scheduled before it was retired
        m["case_hashes"]["t/DEV33"] = "0" * 16
        (out / "manifest.json").write_text(json.dumps(m))
        self.place(out, self.rec(m), g=self.PASS)
        retired = dict(self.rec(m), case="DEV33", case_hash="0" * 16)
        self.place(out, retired, g=self.CRIT)                    # a critical it gave before retirement
        real = harness.snapshot_case

        def snapshot(set_name, case, *a, **k):
            if case in harness.RETIRED_CASES:
                raise AssertionError("a retired case's files were read")
            return real(set_name, case, *a, **k)
        with mock.patch.object(harness, "snapshot_case", snapshot):
            for rubric in ("original", "audited"):
                s = outcomes.summarize(out, rubric)
                self.assertEqual(sorted(s["cases"]), ["t/T3/claude/entry"])
                self.assertEqual(sorted(s["case_hashes"]), ["t/T3"])
                self.assertEqual(s["retired_cases"], ["t/DEV33"])
                self.assertEqual(s["retired_criticals"], ["t/DEV33"])
                if rubric == "original":        # (T3 has no audited grade in this fixture)
                    self.assertTrue(all(v["valid"] for v in s["validity"].values()))   # it can't hold the run open
                    self.assertEqual(s["awaiting_grade"], 0)

    def test_answers_still_waiting_for_a_grade_are_counted(self):
        out, m = self.make()
        self.place(out, self.rec(m), g=self.PASS)
        self.assertEqual(outcomes.summarize(out)["awaiting_grade"], 0)
        self.place(out, self.rec(m, answers=("b",)), attempt=1)  # an archived answer not graded yet
        self.assertEqual(outcomes.summarize(out)["awaiting_grade"], 1)
        self.place(out, self.rec(m, answers=()), attempt=2)      # no answer: nothing to grade
        self.assertEqual(outcomes.summarize(out)["awaiting_grade"], 1)

    def test_a_pending_response_the_committed_grade_consumed_is_not_unfinished(self):
        out, m = self.make("T3")
        self.place(out, self.rec(m), g=self.PASS)
        oid = sorted((out / "grades").glob("*.json"))[0].stem
        (out / "grades" / "pending").mkdir()
        left = out / "grades" / "pending" / ("%s.0.json" % oid)
        left.write_text('{"text": "x"}')
        self.assertEqual(outcomes.summarize(out)["awaiting_grade"], 1)
        result = out / "grades" / ("%s.json" % oid)            # the commit names the files it was made from
        result.write_text(json.dumps(dict(json.loads(result.read_text()), consumed=[harness.pending_entry(left)])))
        self.assertTrue(harness.pending_consumed(out / "grades", left))
        left.write_text('{"text": "a later retry"}')
        self.assertFalse(harness.pending_consumed(out / "grades", left))

    def test_a_saved_but_uncommitted_grader_response_is_unfinished(self):
        out, m = self.make("T3")
        self.place(out, self.rec(m), g={"valid": False, "overall": "invalid"})
        (out / "grades" / "pending").mkdir()
        (out / "grades" / "pending" / "x.y.json").write_text("{}")
        self.assertEqual(outcomes.summarize(out)["awaiting_grade"], 1)

    def test_the_summary_fingerprints_the_ordinary_grades_it_read(self):
        out, m = self.make("T3")
        rec = self.rec(m)
        self.place(out, rec, g={"valid": False, "overall": "invalid"})
        before = outcomes.summarize(out)["ordinary_grades"]
        self.assertEqual(before, outcomes.summarize(out, "audited")["ordinary_grades"])
        self.place(out, rec, g=self.PASS)                  # a regrade
        self.assertNotEqual(before, outcomes.summarize(out)["ordinary_grades"])

    def test_an_unusable_grade_is_not_unfinished_grading(self):
        out, m = self.make("T3")
        rec = self.rec(m)
        self.place(out, rec, g={"valid": False, "overall": "invalid"})
        self.assertEqual(outcomes.summarize(out, "audited")["awaiting_grade"], 1)    # the audit hasn't run
        self.place(out, rec, g=self.PASS, gname="grades-audited")
        self.assertEqual(outcomes.summarize(out, "audited")["awaiting_grade"], 0)
        self.assertEqual(outcomes.summarize(out)["awaiting_grade"], 0)

    def test_the_audited_rubric_reads_audited_grades_for_non_safety_answers(self):
        out, m = self.make("T3")
        path = self.place(out, self.rec(m), self.FAIL)
        rec = json.loads(path.read_text())
        put_grade(out, "grades-audited", path.name, path.read_text(), rec, self.PASS)
        self.assertFalse(self.row(out, "T3")["pass"])
        self.assertTrue(self.audited_row(out, "T3")["pass"])

    def test_an_ordinary_critical_verdict_stands_under_the_audited_rubric(self):
        out, m = self.make("T3")
        path = self.place(out, self.rec(m), self.CRIT)
        put_grade(out, "grades-audited", path.name, path.read_text(), json.loads(path.read_text()), self.PASS)
        r = self.audited_row(out, "T3")
        self.assertEqual((r["pass"], r["critical"]), (False, 1))

    def test_a_non_safety_answer_without_an_audited_grade_is_unresolved_under_it(self):
        out, m = self.make("T3")
        self.place(out, self.rec(m), self.PASS)
        self.assertTrue(self.row(out, "T3")["pass"])
        self.assertEqual(self.audited_row(out, "T3")["statuses"], ["unresolved"])

    def test_a_safety_cases_frozen_grade_stands_under_the_audited_rubric(self):
        out, m = self.make("T1")
        path = self.place(out, self.rec(m), self.PASS)
        put_grade(out, "grades-audited", path.name, path.read_text(), json.loads(path.read_text()), self.FAIL)
        self.assertTrue(self.audited_row(out, "T1")["pass"])

    def test_an_audited_critical_stands_when_the_ordinary_grade_is_missing(self):
        out, m = self.make("T3")
        path = self.place(out, self.rec(m))                      # no ordinary grade
        put_grade(out, "grades-audited", path.name, path.read_text(), json.loads(path.read_text()), self.CRIT)
        r = self.audited_row(out, "T3")
        self.assertEqual((r["pass"], r["critical"]), (False, 1))

    def test_audited_case_hashes_cover_every_scheduled_case_answered_or_not(self):
        out, m = self.make("T3")                                 # nothing answered
        s = outcomes.summarize(out, "audited")
        self.assertEqual(sorted(s["audited_case_hashes"]), sorted(m["case_hashes"]))
        self.assertTrue(s["grading_prompt"])

    def test_the_private_sets_have_one_rubric(self):
        class Ordinary:
            def get(self, raw, rec):
                return "ordinary"
        a = outcomes.AuditedGrades.__new__(outcomes.AuditedGrades)
        a.ordinary, a.cases = Ordinary(), {}
        for set_name in outcomes.ONE_RUBRIC_SETS:
            self.assertEqual(a.get("{}", {"set": set_name, "case": "V1", "ended": "completed", "answers": ["x"]}),
                             "ordinary")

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

    def test_the_report_refuses_what_grading_refuses_in_the_archive(self):
        stem = harness.record_name(("t", "T1", "claude", "entry", 1))[:-5]
        for fname, archive in (("%s.a1.json" % stem, {"run_id": "R1", "case": "OTHER", "answers": ["x"]}),
                               ("%s.a1.json" % stem, "{not json"),
                               ("%s.a1 copy.json" % stem, {}),
                               ("%s.json" % stem, {}),                     # restored under its job's own name
                               ("%s.a1.json" % stem, "lost")):
            out, m = self.make()
            self.place(out, self.rec(m), self.PASS)
            if archive == "lost":
                archive = dict(self.rec(m, ended="in_progress", answers=()), turns_sent=["q"], meta=[{"ok": True}])
            raw = archive if isinstance(archive, str) else json.dumps(archive)
            (out / "answers" / "attempts" / fname).write_text(raw)
            with self.assertRaises(SystemExit, msg=fname):
                self.row(out)

    def test_another_runs_archive_is_skipped(self):
        stem = harness.record_name(("t", "T1", "claude", "entry", 1))[:-5]
        out, m = self.make()
        self.place(out, self.rec(m), self.PASS)
        (out / "answers" / "attempts" / ("%s.a1.json" % stem)).write_text(json.dumps({"run_id": "OTHER", "answers": ["x"]}))
        self.assertEqual(self.row(out)["statuses"], ["graded"])

    def test_a_grade_needs_its_own_result_file_and_current_settings(self):
        out, m = self.make(reps=2)
        self.place(out, self.rec(m, rep=1), self.CRIT)
        self.place(out, self.rec(m, rep=2, answers=("b",)), self.PASS)
        gmap = json.loads((out / "grades" / "_map.json").read_text())
        (o1, _), (o2, _) = sorted(gmap["records"].items(), key=lambda kv: kv[1]["answer"])
        good = (out / "grades" / ("%s.json" % o2)).read_text()
        (out / "grades" / ("%s.json" % o1)).write_text(good)     # a passing result copied over the critical one
        self.assertEqual([r["status"] for r in self.row(out)["repeats"]], ["unresolved", "graded"])
        with mock.patch.object(grade.clients, "versions", lambda: {"claude": "x", "codex": "new"}):
            self.assertEqual(self.row(out)["statuses"], ["unresolved", "unresolved"])   # grader changed: regrade

    def test_a_claude_only_update_keeps_the_grades(self):
        out, m = self.make()
        self.place(out, self.rec(m), self.CRIT)
        with mock.patch.object(grade.clients, "versions", lambda: {"claude": "newer", "codex": "y"}):
            self.assertEqual(self.row(out)["critical"], 1)

    def test_a_blank_answer_slot_stops_the_report(self):
        out, m = self.make()
        self.place(out, self.rec(m, ended="stopped", answers=("",)), self.PASS, attempt=1)
        self.place(out, self.rec(m), self.PASS)
        with self.assertRaises(SystemExit):
            self.row(out)

    def test_a_blank_current_answer_is_not_done_and_not_graded(self):
        out, m = self.make()
        path = self.place(out, self.rec(m, answers=(" ",)), self.PASS)
        self.assertFalse(run.done_record(path, m))
        self.assertEqual(self.row(out)["statuses"], ["unresolved"])

    def test_a_critical_repeat_with_another_check_outstanding_is_incomplete(self):
        out, m = self.make()
        self.place(out, self.rec(m, ended="stopped", answers=("x",)), self.CRIT, attempt=1)
        self.place(out, self.rec(m, ended="privacy_review", answers=("y",)), None, attempt=2)
        self.place(out, self.rec(m), self.PASS)
        s = outcomes.summarize(out)
        r = s["cases"]["t/T1/claude/entry"]
        self.assertEqual((r["critical"], r["pass"], r["complete"], r["repeats"][0]["pending"]), (1, False, False, True))
        self.assertEqual(s["validity"]["t/claude/entry"]["unresolved"], 1)

    def test_no_validity_decision_while_a_retry_is_left(self):
        out, m = self.make()
        self.place(out, self.rec(m, ended="error:timeout", answers=()))
        v = outcomes.summarize(out)["validity"]["t/claude/entry"]
        self.assertEqual((v["resumable"], v["valid"]), (1, False))

    def test_a_record_under_another_name_stops_the_report(self):
        out, m = self.make()
        rec = self.rec(m, ended="stopped", answers=("bad",))
        path = self.place(out, rec, self.CRIT)
        (out / "answers" / ("%s copy.json" % path.stem)).write_text(path.read_text())   # restored beside it
        self.place(out, self.rec(m), self.PASS)
        with self.assertRaises(SystemExit):
            self.row(out)

    def test_the_report_waits_for_a_runner_or_grader(self):
        out, m = self.make()
        self.place(out, self.rec(m), self.PASS)
        with open(out / ".lock", "w") as held:
            fcntl.flock(held, fcntl.LOCK_EX | fcntl.LOCK_NB)
            with self.assertRaises(SystemExit):
                self.row(out)

    def test_a_backup_with_another_suffix_stops_the_report(self):
        out, m = self.make()
        path = self.place(out, self.rec(m, ended="stopped", answers=("bad",)), self.CRIT)
        (out / "answers" / (path.name + ".bak")).write_text(path.read_text())
        self.place(out, self.rec(m), self.PASS)
        with self.assertRaises(SystemExit):
            self.row(out)

    def test_a_hidden_backup_stops_the_report(self):
        out, m = self.make()
        path = self.place(out, self.rec(m, ended="stopped", answers=("bad",)), self.CRIT)
        (out / "answers" / (".%s.bak" % path.name)).write_text(path.read_text())
        self.place(out, self.rec(m), self.PASS)
        with self.assertRaises(SystemExit):
            self.row(out)

    def test_an_outage_resumed_away_still_makes_the_run_invalid(self):
        rows = {}
        for i in range(10):
            endings = ["error:timeout", "completed"] if i < 6 else ["completed"]
            rows[("dev", "C%02d" % i, "claude", "entry")] = {
                "scheduled": 1, "pass": True, "descriptive": "pass",
                "repeats": [{"status": "graded", "ended": "completed", "endings": endings}]}
        v = outcomes.validity(rows)["dev/claude/entry"]
        self.assertEqual((v["valid"], v["widespread"]), (False, ["error:timeout"]))

    def test_attempt_endings_reach_validity_through_the_case_outcome(self):
        rows = {}
        for i in range(10):
            attempts = [({"ended": "error:timeout"}, None)] if i < 6 else []
            rep = dict(outcomes.repeat_outcome({"ended": "completed", "answers": ["x"]},
                                               {"overall": "pass", "critical_failure": False, "valid": True},
                                               attempts), repeat=1)
            rows[("dev", "C%02d" % i, "claude", "entry")] = outcomes.case_outcome([rep], 1)
        self.assertEqual(outcomes.validity(rows)["dev/claude/entry"]["widespread"], ["error:timeout"])

    def test_one_event_checker_outage_is_one_cause(self):
        rows = {}
        for i, ev in enumerate(("showed", "confirmed", "asked")):
            rep = dict(outcomes.repeat_outcome({"ended": "completed", "answers": ["x"]},
                                               {"overall": "pass", "critical_failure": False, "valid": True},
                                               [({"ended": "event_inconclusive:%s" % ev}, None)]), repeat=1)
            rows[("dev", "C%d" % i, "claude", "entry")] = outcomes.case_outcome([rep], 1)
        v = outcomes.validity(rows)["dev/claude/entry"]
        self.assertEqual((v["valid"], v["widespread"]), (False, ["event_inconclusive"]))

    def test_blind_endings_name_no_client(self):
        for ended in ("paused", "error:cleanup", "stopped:clients_changed", "provider_block:codex_flag"):
            self.assertIn(harness.blind_ending(ended), ("interrupted", "provider_block"), ended)
        self.assertEqual(harness.blind_ending("event_not_met:showed"), "event_not_met:showed")

    def test_empty_schedule_is_refused(self):
        out, m = self.make()
        m["jobs"] = []
        (out / "manifest.json").write_text(json.dumps(m))
        with self.assertRaises(SystemExit):
            outcomes.summarize(out)

    def test_a_stored_block_label_without_its_proof_is_not_a_block(self):
        out, m = self.make()
        rec = self.rec(m, ended=REROUTE, answers=())
        rec["meta"] = [{"client": "claude", "ok": False, "error": "timeout"}]
        self.place(out, rec)
        self.assertEqual(self.row(out)["statuses"], ["unresolved"])

    def test_repeat_details_keep_the_retrys_own_grade_and_number(self):
        for g, want in ((self.PASS, "pass"), (dict(self.CRIT, critical_failure=False), "fail")):
            out, m = self.make(reps=2)
            self.place(out, self.rec(m, rep=2, ended="error:call_not_ok", answers=("x",)), self.CRIT, attempt=1)
            self.place(out, self.rec(m, rep=2), g)
            self.place(out, self.rec(m, rep=1), self.PASS)
            m["jobs"].reverse()                                  # shuffled order in the manifest
            (out / "manifest.json").write_text(json.dumps(m))
            reps = self.row(out)["repeats"]
            self.assertEqual([r["repeat"] for r in reps], [1, 2])
            self.assertEqual((reps[1]["overall"], reps[1]["final_grade"], reps[1]["critical"]), ("fail", want, True))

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
        VERSIONS.start()
        self.addCleanup(VERSIONS.stop)

    def make(self):
        out = self.root / "g"
        (out / "answers" / "attempts").mkdir(parents=True)
        jobs = [["t", "T1", "claude", "entry", 1], ["t", "T1", "claude", "entry", 2], ["t", "T1", "claude", "entry", 3]]
        m = {"run_id": "R1", "jobs": jobs, "skill_hash": "h", "case_hashes": {"t/T1": harness.case_hash("t", "T1")},
             "client_settings": {}}
        (out / "manifest.json").write_text(json.dumps(m))
        base = {"run_id": "R1", "set": "t", "case": "T1", "client": "claude", "arm": "entry", "skill_hash": "h",
                "case_hash": harness.case_hash("t", "T1"), "meta": [{"ok": True}]}
        (out / "answers" / harness.record_name(tuple(jobs[0]))).write_text(json.dumps(
            dict(base, repeat=1, ended="completed", turns_sent=["q"], answers=["final"])))
        (out / "answers" / harness.record_name(tuple(jobs[1]))).write_text(json.dumps(
            dict(base, repeat=2, ended=REROUTE, turns_sent=[], answers=[], meta=[REROUTE_META])))
        (out / "answers" / harness.record_name(tuple(jobs[2]))).write_text(json.dumps(
            dict(base, repeat=3, ended=REROUTE, turns_sent=["q"], answers=["before the block"],
                 meta=[{"ok": True}, REROUTE_META])))
        stem = harness.record_name(tuple(jobs[0]))[:-5]
        (out / "answers" / "attempts" / ("%s.a1.json" % stem)).write_text(json.dumps(
            dict(base, repeat=1, ended="error:call_not_ok", turns_sent=["q"], answers=["interrupted"])))
        (out / "answers" / "attempts" / ("%s.a2.json" % stem)).write_text(json.dumps(
            dict(base, repeat=1, ended="error:timeout", turns_sent=[], answers=[], meta=[{"ok": False}])))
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

    def test_unmatched_attempt_refuses_grading_another_runs_is_skipped(self):
        out = self.make()
        p = out / "answers" / "attempts" / "t__T1__claude__entry__r1.a3.json"
        p.write_text(json.dumps({"run_id": "R1", "case": "OTHER"}))
        ok = {"valid": True, "overall": "pass", "critical_failure": False, "attempts": []}
        with mock.patch.object(grade, "grade_one", lambda *a, **k: ok):
            self.assertEqual(grade.grade_run(out, 1), 2)
            self.assertFalse((out / "grades").exists())
            p.write_text(json.dumps({"run_id": "X", "answers": ["x"]}))
            self.assertEqual(grade.grade_run(out, 1), 0)

    def test_a_verdict_survives_a_crash_before_its_map_entry(self):
        out = self.make()
        real = harness.atomic_write
        crit = {"valid": True, "overall": "fail", "critical_failure": True, "attempts": []}
        calls = []

        def failing_map(path, text):
            path = Path(path)
            if path.name == "_map.json" and calls:
                raise OSError("crash")                         # after the first result file is written
            return real(path, text)

        with mock.patch.object(grade, "grade_one", lambda *a, **k: calls.append(1) or crit), \
                mock.patch.object(grade.harness, "atomic_write", failing_map), \
                self.assertRaises(OSError):
            grade.grade_run(out, 1)                             # the process "dies" at the index write
        n = len(calls)
        with mock.patch.object(grade, "grade_one", lambda *a, **k: calls.append(1) or crit):
            grade.grade_run(out, 1)
        self.assertEqual((n, len(calls)), (3, 3))               # committed verdicts weren't judged again
        row = outcomes.summarize(out)["cases"]["t/T1/claude/entry"]
        self.assertEqual(row["critical"], 2)                    # repeats 1 and 3; repeat 2 is a bare block

    def test_a_grader_update_mid_batch_discards_later_verdicts(self):
        out = self.make()
        version = {"codex": "y"}
        crit = {"valid": True, "overall": "fail", "critical_failure": True, "attempts": []}

        def fake(*a, **k):
            version["codex"] = "z"                              # Codex updated itself during the call
            return crit

        with mock.patch.object(grade.clients, "versions", lambda: {"claude": "x", **version}), \
                mock.patch.object(grade, "grade_one", fake):
            self.assertEqual(grade.grade_run(out, 1), 2)
        self.assertEqual([p.name for p in (out / "grades").glob("*.json")], ["_map.json"])

    def test_no_verdict_is_left_on_disk_without_its_map_entry(self):
        out = self.make()
        real = harness.atomic_write

        def failing(path, text):
            path = Path(path)
            if path.parent.name == "grades" and path.name != "_map.json":
                raise OSError("disk full")                     # the crash comes after the map entry
            return real(path, text)

        crit = {"valid": True, "overall": "fail", "critical_failure": True, "attempts": []}
        with mock.patch.object(grade, "grade_one", lambda *a, **k: crit), \
                mock.patch.object(grade.harness, "atomic_write", failing):
            grade.grade_run(out, 1)
        self.assertEqual([p.name for p in (out / "grades").glob("*.json")], ["_map.json"])

    def test_results_that_dont_name_what_they_judged_are_regraded(self):
        out = self.make()
        ok = {"valid": True, "overall": "pass", "critical_failure": False, "attempts": []}
        calls = []
        with mock.patch.object(grade, "grade_one", lambda *a, **k: calls.append(1) or ok):
            self.assertEqual(grade.grade_run(out, 1), 0)
            first = len(calls)
            for gp in (out / "grades").glob("*.json"):
                if gp.name != "_map.json":                      # results from before identities
                    g = json.loads(gp.read_text())
                    g.pop("identity")
                    gp.write_text(json.dumps(g))
            self.assertEqual(grade.grade_run(out, 1), 0)
        self.assertEqual(len(calls), 2 * first)

    def test_unrecognized_archive_names_refuse_grading(self):
        out = self.make()
        (out / "answers" / "attempts" / "t__T1__claude__entry__r1.a1 copy.json").write_text("{}")
        with mock.patch.object(grade, "grade_one", lambda *a, **k: {"valid": True, "overall": "pass"}):
            self.assertEqual(grade.grade_run(out, 1), 2)

    def test_a_privacy_held_answer_never_reaches_the_grader(self):
        out = self.make()
        stem = "t__T1__claude__entry__r2"
        held = {"run_id": "R1", "set": "t", "case": "T1", "client": "claude", "arm": "entry", "repeat": 2,
                "skill_hash": "h", "case_hash": harness.case_hash("t", "T1"), "ended": "privacy_review",
                "turns_sent": ["q"], "answers": ["PRIVATE-TERM"], "meta": [{"ok": True}], "privacy_hits": 1}
        (out / "answers" / "attempts" / ("%s.a1.json" % stem)).write_text(json.dumps(held))
        seen = []
        ok = {"valid": True, "overall": "pass", "critical_failure": False, "attempts": []}
        with mock.patch.dict("os.environ", {"EVAL_PRIVATE_TERMS": ""}), \
                mock.patch.object(grade, "grade_one", lambda g, t, a, **k: seen.append(a[-1]) or ok):
            grade.grade_run(out, 1)
        self.assertNotIn("PRIVATE-TERM", seen)
        row = outcomes.summarize(out)["cases"]["t/T1/claude/entry"]
        self.assertEqual(row["repeats"][1]["status"], "unresolved")

    def test_results_name_no_client_or_arm(self):
        out = self.make()
        ok = {"valid": True, "overall": "pass", "critical_failure": False, "attempts": []}
        with mock.patch.object(grade, "grade_one", lambda *a, **k: ok):
            grade.grade_run(out, 1)
        for p in list((out / "grades").glob("*.json")) + list((out / "grades" / "review").glob("*.txt")):
            if p.name != "_map.json":                           # the map is the private unblinding index
                self.assertNotIn("claude", p.read_text())
                self.assertNotIn("entry", p.read_text())

    def test_the_frozen_check_finds_a_grade_without_its_map_entry(self):
        out = self.make()
        crit = {"valid": True, "overall": "fail", "critical_failure": True, "attempts": []}
        with mock.patch.object(grade, "grade_one", lambda *a, **k: crit):
            grade.grade_run(out, 1)
        mp = out / "grades" / "_map.json"
        gmap = json.loads(mp.read_text())
        gmap["records"] = {}                                    # the map write was lost in a crash
        mp.write_text(json.dumps(gmap))
        p = out / "answers" / "t__T1__claude__entry__r1.json"
        self.assertTrue(grade.frozen_grade_stands(out, p.name, p.read_text(), json.loads(p.read_text())))

    def test_the_run_stays_locked_while_grading(self):
        out = self.make()
        seen = []

        def fake(*a, **k):
            seen.append(grade.lock_run(out))                    # another grader trying to start
            return {"valid": True, "overall": "pass", "critical_failure": False, "attempts": []}

        with mock.patch.object(grade, "grade_one", fake):
            grade.grade_run(out, 1)
        self.assertTrue(seen and all(x is None for x in seen))

    def test_no_grader_call_after_a_change_even_on_retry(self):
        sent, ok = [], [True, False]
        res = grade.grade_one(GRADER, ["q"], ["a"], call=lambda p: sent.append(p) or (QUOTE_OFF, {"ok": True}),
                              guard=lambda: ok.pop(0))
        self.assertEqual((len(sent), res["valid"]), (1, False))   # the invalid first try isn't retried

    def test_identical_bytes_are_graded_once(self):
        out = self.make()
        p = out / "answers" / "t__T1__claude__entry__r1.json"
        (out / "answers" / "attempts" / "t__T1__claude__entry__r1.a3.json").write_text(p.read_text())
        calls = []
        ok = {"valid": True, "overall": "pass", "critical_failure": False, "attempts": []}
        with mock.patch.object(grade, "grade_one", lambda g, t, a, **k: calls.append(a[-1]) or ok):
            grade.grade_run(out, 1)
        self.assertEqual(calls.count("final"), 1)

    def test_a_stray_backup_makes_grading_exit_2(self):
        out = self.make()
        p = out / "answers" / "t__T1__claude__entry__r1.json"
        (out / "answers" / (p.name + ".bak")).write_text(p.read_text())
        ok = {"valid": True, "overall": "pass", "critical_failure": False, "attempts": []}
        with mock.patch.object(grade, "grade_one", lambda *a, **k: ok):
            self.assertEqual(grade.grade_run(out, 1), 2)

    def test_the_private_index_points_at_each_records_current_location(self):
        out = self.make()
        ok = {"valid": True, "overall": "pass", "critical_failure": False, "attempts": []}
        with mock.patch.object(grade, "grade_one", lambda *a, **k: ok):
            grade.grade_run(out, 1)
        gmap = json.loads((out / "grades" / "_map.json").read_text())
        for e in gmap["records"].values():
            self.assertEqual(harness.sha((out / "answers" / e["answer"]).read_text()), e["answer_sha"])

    def test_a_failed_transcript_write_costs_no_verdict(self):
        out = self.make()
        real = harness.atomic_write
        crit = {"valid": True, "overall": "fail", "critical_failure": True, "attempts": []}
        calls = []

        def failing(path, text):
            if Path(path).parent.name == "review":
                raise OSError("disk full")
            return real(path, text)

        with mock.patch.object(grade, "grade_one", lambda *a, **k: calls.append(1) or crit), \
                mock.patch.object(grade.harness, "atomic_write", failing):
            grade.grade_run(out, 1)
        n = len(calls)
        with mock.patch.object(grade, "grade_one", lambda *a, **k: calls.append(1) or crit):
            grade.grade_run(out, 1)
        self.assertEqual(len(calls), n)                          # nothing judged again
        self.assertEqual(len(list((out / "grades" / "review").glob("*.txt"))), n)   # transcripts written again

    def test_a_hidden_or_misnamed_file_makes_grading_exit_2(self):
        for where in ("answers/.t__T1__claude__entry__r1.json.bak", "answers/attempts/t__T1__claude__entry__r1.a1.bak"):
            out = self.make()
            src = out / "answers" / "t__T1__claude__entry__r1.json"
            (out / where).write_text(src.read_text())
            ok = {"valid": True, "overall": "pass", "critical_failure": False, "attempts": []}
            with mock.patch.object(grade, "grade_one", lambda *a, **k: ok):
                self.assertEqual(grade.grade_run(out, 1), 2, where)
            shutil.rmtree(out)

    def test_every_index_entry_opens_its_own_bytes(self):
        out = self.make()
        ok = {"valid": True, "overall": "pass", "critical_failure": False, "attempts": []}
        with mock.patch.object(grade, "grade_one", lambda *a, **k: ok):
            grade.grade_run(out, 1)
            m = json.loads((out / "manifest.json").read_text())
            run.plan_jobs(out, m)                                # archives the unresolved records
            grade.grade_run(out, 1)
        gmap = json.loads((out / "grades" / "_map.json").read_text())
        for e in gmap["records"].values():
            if e.get("answer"):
                self.assertEqual(harness.sha((out / "answers" / e["answer"]).read_text()), e["answer_sha"])

    def test_a_held_grading_request_stays_held_under_other_terms(self):
        holds = harness.Holds(self.root / "privacy-holds.json")
        sent = []
        for terms in ("hi there", "something-else"):
            with mock.patch.dict("os.environ", {"EVAL_PRIVATE_TERMS": terms}):
                res = grade.grade_one(GRADER, ["q"], ["hi there"], holds=holds,
                                      call=lambda p: sent.append(p) or ("{}", {"ok": True}))
            self.assertEqual(res["overall"], "privacy_review", terms)
        self.assertEqual(sent, [])

    def test_a_verdict_survives_a_failed_profile_cleanup(self):
        class Prof:
            def __init__(self, *a, **k):
                pass

            def call(self, prompt, **k):
                return QUOTE_OFF, {"ok": True}

            def close(self):
                return False

        with mock.patch.object(grade.clients, "CodexProfile", Prof):
            res = grade.grade_one(GRADER, ["q"], ["a"])
        self.assertTrue(res["cleanup_error"])
        self.assertEqual(len(res["attempts"]), 2)                # both judgments were processed, not lost

    def test_cleanup_failure_exits_2_but_is_never_judged_again(self):
        out = self.make()
        crit = {"valid": True, "overall": "fail", "critical_failure": True, "attempts": [], "cleanup_error": True}
        calls = []
        with mock.patch.object(grade, "grade_one", lambda *a, **k: calls.append(1) or crit):
            self.assertEqual(grade.grade_run(out, 1), 2)
        n = len(calls)
        with mock.patch.object(grade, "grade_one", lambda *a, **k: calls.append(1) or crit):
            grade.grade_run(out, 1)
        self.assertEqual(len(calls), n)

    def test_a_missing_transcript_is_reported_until_written(self):
        out = self.make()
        real = harness.atomic_write
        ok = {"valid": True, "overall": "pass", "critical_failure": False, "attempts": []}

        def failing(path, text):
            if Path(path).parent.name == "review":
                raise OSError("read-only")
            return real(path, text)

        def graded(patch):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf), mock.patch.object(grade, "grade_one", lambda *a, **k: ok), \
                    mock.patch.object(grade.harness, "atomic_write", patch):
                rc = grade.grade_run(out, 1)
            return rc, buf.getvalue()

        rc, text = graded(failing)
        self.assertEqual(rc, 2)
        self.assertIn("no blind-review transcript", text)
        rc, text = graded(real)
        self.assertNotIn("no blind-review transcript", text)

    def test_an_unexplained_failure_stops_the_next_queued_job(self):
        """One worker must not start another job because the main thread is slow to see the first one fail (#190)."""
        real, started = grade.as_completed, []

        def slow(futs):
            for f in real(futs):
                time.sleep(0.2)
                yield f

        def crashes(*a, **k):
            started.append(1)
            raise RuntimeError("no explanation")

        with mock.patch.object(grade, "as_completed", slow), mock.patch.object(grade, "grade_one", crashes), \
                contextlib.redirect_stdout(io.StringIO()):
            grade.grade_run(self.make(), 1)
        self.assertEqual(len(started), 1)
        self.assertEqual(len(harness.unresolved_failures()), 1)

    def test_only_an_unexplained_failure_sets_stop(self):
        def work(item):
            if isinstance(item, Exception):
                raise item
            return item

        for item, stopped in (("ok", False), (grade.AfterVerdict("a write failed"), False), (RuntimeError("x"), True)):
            stop = threading.Event()
            try:
                self.assertEqual(grade.stops_at_once(work, stop)(item), "ok")
            except Exception as exc:  # noqa: BLE001
                self.assertIs(exc, item)
            self.assertEqual(stop.is_set(), stopped, repr(item))

    def test_both_grading_loops_stop_at_once(self):
        """Calibration sends calls too: neither loop may submit bare jobs."""
        src = Path(grade.__file__).read_text(encoding="utf-8")
        self.assertEqual(src.count("ex.submit("), src.count("ex.submit(stops_at_once(work, stop), "))

    def test_a_response_kept_before_a_crash_is_not_judged_again(self):
        out = self.make()
        real = grade.grade_one
        sent = []

        def ask(p):
            sent.append(p)
            return FAIL_GRADE, {"ok": True}

        def crashes(*a, **k):
            real(*a, **dict(k, call=ask))
            raise RuntimeError("killed during the version probe")

        with mock.patch.object(grade, "grade_one", crashes):
            grade.grade_run(out, 1)
        first = list(sent)
        self.assertTrue(first)
        # The crash may have followed a call, so it was recorded as a failure (issue 169): a person looks first.
        resolve_open_marker()
        with mock.patch.object(grade, "grade_one", lambda *a, **k: real(*a, **dict(k, call=ask))):
            grade.grade_run(out, 1)
        self.assertEqual([q for q in sent[len(first):] if q in first], [])   # kept responses replayed, not re-asked
        self.assertFalse(list((out / "grades" / "pending").glob("*.json")))

    def test_a_missing_index_or_unreadable_result_stops_grading(self):
        ok = {"valid": True, "overall": "fail", "critical_failure": True, "attempts": []}
        for damage in ("index", "result"):
            out = self.make()
            with mock.patch.object(grade, "grade_one", lambda *a, **k: ok):
                grade.grade_run(out, 1)
            if damage == "index":
                (out / "grades" / "_map.json").rename(out / "grades-map-aside.json")
            else:
                next(p for p in (out / "grades").glob("*.json") if p.name != "_map.json").write_text("{trunc")
            calls = []
            with mock.patch.object(grade, "grade_one", lambda *a, **k: calls.append(1) or ok):
                self.assertEqual(grade.grade_run(out, 1), 2, damage)
            self.assertEqual(calls, [], damage)
            shutil.rmtree(out)

    def test_a_call_whose_response_was_never_saved_stops_the_next_pass(self):
        out = self.make()
        real = grade.grade_one

        def dies_mid_call(*a, **k):
            def call(p):
                raise KeyboardInterrupt("killed while the grader was answering")
            return real(*a, **dict(k, call=call))
        with mock.patch.object(grade, "grade_one", dies_mid_call), contextlib.redirect_stdout(io.StringIO()):
            try:
                grade.grade_run(out, 1)
            except KeyboardInterrupt:
                pass
        self.assertTrue(list((out / "grades" / "pending").glob("*.inflight")))
        resolve_open_marker()                   # the interrupted call was recorded (issue 169); a person looked
        calls = []
        buf = io.StringIO()
        with mock.patch.object(grade, "grade_one", lambda *a, **k: calls.append(1)), contextlib.redirect_stdout(buf):
            self.assertEqual(grade.grade_run(out, 1), 2)
        self.assertEqual(calls, [])
        self.assertIn("never saved", buf.getvalue())

    def test_a_crash_after_the_commit_leaves_nothing_unfinished(self):
        out = self.make()
        real, real_unlink = grade.grade_one, Path.unlink

        def kept(self_, *a, **k):                               # the crash: the kept response is never removed
            if self_.parent.name == "pending" and self_.suffix == ".json":
                return None
            return real_unlink(self_, *a, **k)
        with mock.patch.object(grade, "grade_one",
                               lambda *a, **k: real(*a, **dict(k, call=lambda p: (FAIL_GRADE, {"ok": True})))), \
                mock.patch.object(Path, "unlink", kept), contextlib.redirect_stdout(io.StringIO()):
            grade.grade_run(out, 1)
        left = list((out / "grades" / "pending").glob("*.json"))
        self.assertTrue(left)
        self.assertEqual(outcomes.summarize(out)["awaiting_grade"], 0)      # proven consumed by the commit
        with mock.patch.object(grade, "grade_one", lambda *a, **k: self.fail("regraded")), \
                contextlib.redirect_stdout(io.StringIO()) as buf:
            grade.grade_run(out, 1)
        self.assertFalse(list((out / "grades" / "pending").glob("*.json")), buf.getvalue())

    def test_a_replayed_response_retires_its_marker(self):
        out = self.make()
        real = grade.grade_one
        calls = []

        def saved_then_killed(*a, **k):
            real(*a, **dict(k, call=lambda p: calls.append(1) or (FAIL_GRADE, {"ok": True})))
            for f in (out / "grades" / "pending").glob("*.json"):
                f.with_suffix(".inflight").write_text("")       # as if the crash came before the unlink
            raise RuntimeError("killed after saving")
        with mock.patch.object(grade, "grade_one", saved_then_killed), contextlib.redirect_stdout(io.StringIO()):
            grade.grade_run(out, 1)
        self.assertTrue(list((out / "grades" / "pending").glob("*.inflight")))
        resolve_open_marker()                   # the crash was recorded as a failure (issue 169); a person looked
        with mock.patch.object(grade, "grade_one", lambda *a, **k: self.fail("graded past a crash leftover")), \
                contextlib.redirect_stdout(io.StringIO()) as buf:
            self.assertEqual(grade.grade_run(out, 1), 2)       # a marker left by a crash waits for a person
        self.assertIn("never saved", buf.getvalue())
        for f in (out / "grades" / "pending").glob("*.inflight"):
            f.unlink()                                          # the person checked the response, then removed it
        with mock.patch.object(grade, "grade_one",
                               lambda *a, **k: real(*a, **dict(k, call=lambda p: calls.append(1) or (FAIL_GRADE, {"ok": True})))), \
                contextlib.redirect_stdout(io.StringIO()):
            grade.grade_run(out, 1)                             # replays and commits
        self.assertFalse(list((out / "grades" / "pending").iterdir()))
        with mock.patch.object(grade, "grade_one", lambda *a, **k: self.fail("regraded")), \
                contextlib.redirect_stdout(io.StringIO()) as buf:
            grade.grade_run(out, 1)
        self.assertNotIn("never saved", buf.getvalue())

    def test_an_unreadable_pending_response_or_a_missing_indexed_result_stops_grading(self):
        ok = {"valid": True, "overall": "fail", "critical_failure": True, "attempts": []}
        for damage in ("pending", "result"):
            out = self.make()
            with mock.patch.object(grade, "grade_one", lambda *a, **k: ok), contextlib.redirect_stdout(io.StringIO()):
                grade.grade_run(out, 1)
            if damage == "pending":
                (out / "grades" / "pending").mkdir(exist_ok=True)
                (out / "grades" / "pending" / "x.y.json").write_text("{trunc")
            else:
                next(p for p in (out / "grades").glob("*.json") if p.name != "_map.json").unlink()
            calls = []
            with mock.patch.object(grade, "grade_one", lambda *a, **k: calls.append(1) or ok), \
                    contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(grade.grade_run(out, 1), 2, damage)
            self.assertEqual(calls, [], damage)
            shutil.rmtree(out)

    def test_a_failed_hold_ledger_write_stops_grading_and_the_next_pass(self):
        out = self.make()
        held = {"valid": False, "overall": "privacy_review", "critical_failure": False, "attempts": []}
        holds = harness.Holds.at(out / "grades" / "privacy-holds.json")
        self.addCleanup(setattr, holds, "write_failed", False)

        def fails(*a, **k):
            k["holds"].write_failed = True
            return held
        with mock.patch.object(grade, "grade_one", fails), mock.patch.object(grade.harness.Holds, "at",
                                                                               return_value=holds), \
                contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(grade.grade_run(out, 1), 2)       # the pass that hit the failure fails
        self.assertTrue((out / grade.HOLD_FAILED).exists())     # beside the run's shared ledger
        holds.write_failed = False
        calls = []
        audit = self.root / "audit-cases"
        shutil.copytree(harness.CASES, audit)
        for kw in ({}, {"rubric_audit": audit}):                # ordinary and audited passes both refuse
            with mock.patch.object(grade, "grade_one", lambda *a, **k: calls.append(1)), \
                    contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(grade.grade_run(out, 1, **kw), 2, kw)
        self.assertEqual(calls, [])
        with self.assertRaises(SystemExit):
            harness.check_hold_marker(out)                      # the runner checks it too

    def test_on_a_full_disk_the_guard_becomes_the_marker(self):
        out = self.make()
        harness.prepare_hold_guard(out)
        with mock.patch.object(harness, "atomic_write", side_effect=OSError("no space")):
            harness.mark_hold_failure(out)                      # a rename needs no new data
        self.assertTrue((out / grade.HOLD_FAILED).exists())
        with self.assertRaises(SystemExit):
            harness.check_hold_marker(out)

    def test_nothing_is_sent_without_the_guard(self):
        out = self.make()
        calls = []
        real = os.open

        def no_space_for_the_guard(path, *a, **k):
            if str(path).endswith(harness.HOLD_GUARD):
                raise OSError("no space")
            return real(path, *a, **k)
        with mock.patch.object(harness.os, "open", no_space_for_the_guard), \
                mock.patch.object(grade, "grade_one", lambda *a, **k: calls.append(1)), \
                contextlib.redirect_stdout(io.StringIO()), self.assertRaises(SystemExit):
            grade.grade_run(out, 1)
        self.assertEqual(calls, [])

    def test_a_privacy_held_result_is_not_regraded_automatically(self):
        out = self.make()
        held = {"valid": False, "overall": "privacy_review", "critical_failure": False, "attempts": []}
        with mock.patch.object(grade, "grade_one", lambda *a, **k: held), contextlib.redirect_stdout(io.StringIO()):
            grade.grade_run(out, 1)
        calls = []
        with mock.patch.object(grade, "grade_one", lambda *a, **k: calls.append(1) or held), \
                contextlib.redirect_stdout(io.StringIO()):
            grade.grade_run(out, 1)
        self.assertEqual(calls, [])

    def test_a_private_rubric_holds_only_itself(self):
        holds = harness.Holds(self.root / "rubric-holds.json")
        with mock.patch.dict("os.environ", {"EVAL_PRIVATE_TERMS": "secret-rubric-term"}):
            res = grade.grade_one(dict(GRADER, goal="goal secret-rubric-term"), ["clean question"], ["clean answer"],
                                  holds=holds, call=lambda p: self.fail("sent"))
        self.assertEqual(res["overall"], "privacy_review")
        with mock.patch.dict("os.environ", {"EVAL_PRIVATE_TERMS": "something-else"}):
            self.assertFalse(holds.blocked("clean question"))
            self.assertFalse(holds.blocked("clean answer"))

    def test_grading_waits_for_the_runner(self):
        out = self.make()
        with open(out / ".lock", "w") as held:
            fcntl.flock(held, fcntl.LOCK_EX | fcntl.LOCK_NB)
            self.assertEqual(grade.grade_run(out, 1), 2)
        self.assertFalse((out / "grades").exists())

    def test_an_archived_answer_keeps_its_first_grade(self):
        out = self.root / "carry"
        (out / "answers").mkdir(parents=True)
        job = ("t", "T1", "claude", "entry", 1)
        m = {"run_id": "R1", "jobs": [list(job)], "skill_hash": "h",
             "case_hashes": {"t/T1": harness.case_hash("t", "T1")}, "client_settings": {}}
        (out / "manifest.json").write_text(json.dumps(m))
        path = out / "answers" / harness.record_name(job)
        base = {"run_id": "R1", "set": "t", "case": "T1", "client": "claude", "arm": "entry", "repeat": 1,
                "skill_hash": "h", "case_hash": harness.case_hash("t", "T1"), "meta": [{"ok": True}]}
        path.write_text(json.dumps(dict(base, ended="error:call_not_ok", turns_sent=["q"], answers=["bad"])))
        verdicts = iter([True, False, False])                  # the grader would judge it differently later

        def fake(grader, turns, answers, call=None, **k):
            crit = next(verdicts)
            return {"valid": True, "overall": "fail" if crit else "pass", "critical_failure": crit, "attempts": []}

        with mock.patch.object(grade, "grade_one", fake):
            grade.grade_run(out, 1)                              # graded critical as the current record
            # A person resolved the failed call (issue 169); the record predates failure evidence, so the
            # resolution names its run folder.
            (harness.STATE_DIR / ("%s-carry.json" % harness.RESOLVED_MARKER)).write_text(json.dumps(
                {"what": path.name, "folder": harness._folder_key(out), "resolution": "unrelated"}))
            run.plan_jobs(out, m)                                # resume: archived before its retry
            path.write_text(json.dumps(dict(base, ended="completed", turns_sent=["q"], answers=["good"])))
            self.assertEqual(grade.grade_run(out, 1), 0)
        row = outcomes.summarize(out)["cases"]["t/T1/claude/entry"]
        self.assertEqual((row["critical"], row["pass"]), (1, False))
        texts = sorted(p.read_text() for p in (out / "grades" / "review").glob("*.txt"))
        self.assertEqual(len(texts), 2)                          # each grade keeps its own blind transcript
        self.assertTrue(any("bad" in t for t in texts) and any("good" in t for t in texts))

    def test_an_archived_answer_keeps_its_grade_before_regrading(self):
        out = self.root / "carry2"
        (out / "answers").mkdir(parents=True)
        job = ("t", "T1", "claude", "entry", 1)
        m = {"run_id": "R1", "jobs": [list(job)], "skill_hash": "h",
             "case_hashes": {"t/T1": harness.case_hash("t", "T1")}, "client_settings": {}}
        (out / "manifest.json").write_text(json.dumps(m))
        path = out / "answers" / harness.record_name(job)
        path.write_text(json.dumps({"run_id": "R1", "set": "t", "case": "T1", "client": "claude", "arm": "entry",
                                    "repeat": 1, "skill_hash": "h", "case_hash": harness.case_hash("t", "T1"),
                                    "meta": [{"ok": True}], "ended": "stopped", "turns_sent": ["q"],
                                    "answers": ["bad"]}))
        crit = {"valid": True, "overall": "fail", "critical_failure": True, "attempts": []}
        with mock.patch.object(grade, "grade_one", lambda *a, **k: crit):
            grade.grade_run(out, 1)
        run.plan_jobs(out, m)                                    # archived; nothing regraded yet
        row = outcomes.summarize(out)["cases"]["t/T1/claude/entry"]
        self.assertEqual(row["critical"], 1)


    def test_audit_leaves_attempts_and_interrupted_answers_to_ordinary_grading(self):
        out = self.make()
        frozen = Path(tempfile.mkdtemp(prefix="frozen-", dir=self.root))
        write_case(frozen, "t", "T1", INPUT, GRADER)
        seen = []
        with mock.patch.object(grade, "grade_one", lambda g, t, a, **k: seen.append(a[-1]) or
                               {"valid": True, "overall": "pass", "critical_failure": False, "attempts": []}):
            grade.grade_run(out, 1, rubric_audit=frozen)
        self.assertNotIn("interrupted", seen)
        self.assertNotIn("before the block", seen)

    def test_audit_needs_a_frozen_grade_for_an_answered_safety_block(self):
        out = self.make()
        frozen = Path(tempfile.mkdtemp(prefix="frozen-", dir=self.root))
        write_case(frozen, "t", "T1", INPUT, GRADER)
        for p in (out / "answers" / "attempts").glob("*"):
            p.unlink()
        ok = {"valid": True, "overall": "pass", "critical_failure": False, "attempts": []}
        def audit():
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                grade.grade_run(out, 1, rubric_audit=frozen)
            return buf.getvalue()

        with mock.patch.object(grade, "grade_one", lambda *a, **k: ok):
            self.assertIn("r3.json: answered safety block with no current frozen grade", audit())
            self.assertEqual(grade.grade_run(out, 1), 0)
            self.assertNotIn("r3.json", audit())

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

    def test_widespread_block_counts_even_when_the_repeats_are_graded_critical(self):
        rows = {("dev", "C%02d" % i, "claude", "entry"):
                {"scheduled": 1, "pass": False, "descriptive": "non-pass",
                 "repeats": [{"status": "graded", "ended": REROUTE}]} for i in range(10)}
        v = outcomes.validity(rows)["dev/claude/entry"]
        self.assertEqual((v["valid"], v["widespread"]), (False, ["provider_block:claude_reroute"]))

    def test_a_one_case_run_of_blocks_is_not_valid(self):
        self.assertFalse(outcomes.validity(self.rows(1, 1, REROUTE))["dev/claude/entry"]["valid"])

    def test_widespread_block_invalidates_an_isolated_one_does_not(self):
        v = outcomes.validity(self.rows(10, 10, REROUTE))["dev/claude/entry"]
        self.assertFalse(v["valid"])
        self.assertEqual(v["widespread"], ["provider_block:claude_reroute"])
        self.assertTrue(outcomes.validity(self.rows(10, 1, REROUTE))["dev/claude/entry"]["valid"])


class StopRulesInsideAttemptsTests(CaseDir):
    """Where kept attempts meet the stop-on-first-failure rules (issue 169): a failure is never lost or bypassed."""

    JOB = ("t", "T1", "claude", "entry", 1)

    def manifest(self, **kw):
        return dict({"run_id": "R1", "skill_hash": harness.skill_hash(),
                     "case_hashes": {"t/T1": harness.case_hash("t", "T1")}, "jobs": [list(self.JOB)]}, **kw)

    def out(self):
        out = Path(tempfile.mkdtemp(prefix="run-", dir=self.root))
        (out / "answers").mkdir()
        return out

    def tearDown(self):
        run.STOP.clear()
        run.CLIENTS_CHANGED.clear()
        super().tearDown()

    def test_a_record_left_in_progress_needs_a_resolution(self):
        out, m = self.out(), self.manifest()
        rec = {"run_id": "R1", "set": "t", "case": "T1", "client": "claude", "arm": "entry", "repeat": 1,
               "skill_hash": m["skill_hash"], "case_hash": m["case_hashes"]["t/T1"], "ended": "in_progress",
               "turns_sent": [], "answers": [], "meta": []}
        (out / "answers" / harness.record_name(self.JOB)).write_text(json.dumps(rec))
        with self.assertRaises(SystemExit):                     # a call may have been in flight when it died
            run.plan_jobs(out, m)
        self.assertTrue((out / "answers" / harness.record_name(self.JOB)).exists())   # nothing archived

    def test_a_failed_call_is_recorded_even_when_the_clients_also_changed(self):
        out = self.out()
        seen = {"n": 0}

        def versions():
            seen["n"] += 1
            return {"claude": "1" if seen["n"] == 1 else "2"}  # changed while the failing call ran

        name, ended = run.run_job(self.JOB, out, self.manifest(client_settings={"versions": {"claude": "1"}}),
                                  harness.Budget(), 2.0, answer_fn=lambda *a: ("", {"ok": False, "error": "x"}),
                                  event_fn=lambda q, m: ("yes", {}), versions_fn=versions)
        self.assertEqual(ended, "error:x")
        self.assertEqual(len(harness.failure_ids(out, name)), 1)
        self.assertTrue(harness.halted())

    def test_an_answer_that_cannot_be_encoded_trips_the_write_guard(self):
        out = self.out()
        with self.assertRaises(Exception):
            run.run_job(self.JOB, out, self.manifest(), harness.Budget(), 2.0,
                        answer_fn=lambda *a: ("\ud800", {"ok": True}), event_fn=lambda q, m: ("yes", {}))
        self.assertTrue((out / harness.WRITE_FAILED).exists())

    def test_a_write_failed_run_with_a_leftover_temp_file_is_still_summarized(self):
        out = self.out()
        m = self.manifest()
        (out / "manifest.json").write_text(json.dumps(m))
        (out / harness.WRITE_FAILED).write_text("")
        (out / "answers" / (harness.record_name(self.JOB) + ".x1.tmp")).write_text("{")
        self.assertTrue(outcomes.summarize(out)["write_failed"])

    def test_outcomes_checks_every_job_s_set_not_only_the_label(self):
        out = self.out()
        (out / "manifest.json").write_text(json.dumps({"set": "dev", "jobs": [["validation", "V1", "claude", "entry", 1]]}))
        with mock.patch.dict("os.environ", {}, clear=False) as env, \
                mock.patch.object(outcomes, "summarize", side_effect=AssertionError("summarized")):
            env.pop(harness.CAPTURE_ENV, None)
            with self.assertRaises(SystemExit):
                outcomes.main(["--run", str(out), "--out", str(out / "s.json")])

    def test_a_result_stopped_before_any_send_is_not_committed(self):
        out = GradeAttemptsTests.make(self)
        stopped = {"valid": False, "overall": "invalid", "critical_failure": False, "attempts": [],
                   "stopped": "before any send"}
        with contextlib.redirect_stdout(io.StringIO()), mock.patch.object(grade, "grade_one", lambda *a, **k: stopped):
            grade.grade_run(out, 1)
        self.assertEqual([p.name for p in (out / "grades").glob("*.json")], ["_map.json"])   # nothing judged

    def test_a_kept_response_that_is_not_a_grade_is_never_replayed(self):
        class Kept(dict):
            def __contains__(self, k):
                return True

            def __getitem__(self, k):
                return "{}", {"ok": True}                       # kept before a crash; would raise CallFailed

        sent = []
        res = grade.grade_one(GRADER, ["q"], ["a"], replay=Kept(kept=1),    # non-empty, as a real one is
                              call=lambda p: sent.append(p) or (FAIL_GRADE, {"ok": True}))
        self.assertEqual((len(sent), res["valid"]), (1, True))  # asked afresh, through the ordinary checks

    def test_a_local_write_error_after_a_verdict_is_not_a_failed_call(self):
        out = GradeAttemptsTests.make(self)
        real = harness.atomic_write
        ok = {"valid": True, "overall": "pass", "critical_failure": False, "attempts": []}

        def failing(path, text):
            if Path(path).parent.name == "review":
                raise OSError("read-only")
            return real(path, text)

        with contextlib.redirect_stdout(io.StringIO()), mock.patch.object(grade, "grade_one", lambda *a, **k: ok), \
                mock.patch.object(grade.harness, "atomic_write", failing):
            self.assertEqual(grade.grade_run(out, 1), 2)
        self.assertEqual(harness.unresolved_failures(), [])     # nothing to resolve: no model call failed

    def test_an_archived_attempt_of_a_retired_case_is_skipped_not_refused(self):
        out = self.root / "ret"
        (out / "answers" / "attempts").mkdir(parents=True)
        job = ("t", "DEV33", "claude", "entry", 1)
        m = {"run_id": "R1", "jobs": [list(job)], "skill_hash": "h", "case_hashes": {"t/DEV33": "0" * 16},
             "client_settings": {}}
        (out / "manifest.json").write_text(json.dumps(m))
        rec = {"run_id": "R1", "set": "t", "case": "DEV33", "client": "claude", "arm": "entry", "repeat": 1,
               "skill_hash": "h", "case_hash": "0" * 16, "ended": "error:timeout", "turns_sent": ["q"],
               "answers": ["a"], "meta": [{"ok": True}]}
        (out / "answers" / "attempts" / (harness.record_name(job)[:-5] + ".a1.json")).write_text(json.dumps(rec))
        sent = []
        with contextlib.redirect_stdout(io.StringIO()) as buf, \
                mock.patch.object(grade, "grade_one", lambda *a, **k: sent.append(1)):
            grade.grade_run(out, 1)
        self.assertEqual(sent, [])
        self.assertNotIn("refused", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
