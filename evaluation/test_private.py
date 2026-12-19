"""Offline tests for the private-set guard and evaluation/private.py (0.3.0 plan, Parts B1 and B4)."""

import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import harness  # noqa: E402
import outcomes  # noqa: E402
import private  # noqa: E402


class Guard(unittest.TestCase):
    """The checkout rule, alone: private storage is taken to hold everything, so only a checkout refuses."""

    def setUp(self):
        patch = mock.patch.object(harness, "PRIVATE_ROOT", Path("/"))
        patch.start()
        self.addCleanup(patch.stop)

    def test_private_sets_need_the_wrapper(self):
        with mock.patch.dict("os.environ", {}, clear=False) as env:
            env.pop(harness.CAPTURE_ENV, None)
            for s in harness.PRIVATE_SETS:
                with self.assertRaises(SystemExit):
                    harness.require_private_capture(s)
            harness.require_private_capture("dev")          # public sets are untouched
            harness.require_private_capture("dev", harness.ROOT / "evaluation" / "x")

    def test_only_plain_set_names_are_accepted(self):
        with mock.patch.dict("os.environ", {}, clear=False) as env:
            env.pop(harness.CAPTURE_ENV, None)
            for name in ("./validation", "validation/", "Validation", "../cases/validation", "holdout-b/."):
                with self.assertRaises(SystemExit, msg=name):
                    harness.require_private_capture(name)
            with self.assertRaises(SystemExit):                 # a manifest's jobs are checked, not just its label
                harness.require_private_capture(["dev", "validation"])

    def test_under_the_wrapper_private_output_must_leave_the_checkout(self):
        with mock.patch.dict("os.environ", {harness.CAPTURE_ENV: "1"}):
            harness.require_private_capture("validation", tempfile.gettempdir())
            with self.assertRaisesRegex(SystemExit, "checkout"):
                harness.require_private_capture("validation", harness.ROOT / "evaluation" / "runs")

    def test_a_tilde_path_is_taken_literally_as_the_scripts_open_it(self):
        # The scripts don't expand "~", so neither does the guard: from the checkout, "~/x" is inside it.
        with mock.patch.dict("os.environ", {harness.CAPTURE_ENV: "1"}), contextlib.chdir(harness.ROOT):
            with self.assertRaisesRegex(SystemExit, "checkout"):
                harness.require_private_capture("validation", "~/runs/validation")

    def test_another_spelling_of_the_checkout_is_the_checkout(self):
        other = Path(str(harness.ROOT).swapcase())
        if not other.exists():
            self.skipTest("this volume is case-sensitive")
        with mock.patch.dict("os.environ", {harness.CAPTURE_ENV: "1"}):
            with self.assertRaisesRegex(SystemExit, "checkout"):
                harness.require_private_capture("validation", other / "runs" / "validation")

    def test_every_worktree_is_a_checkout(self):
        with tempfile.TemporaryDirectory() as other, mock.patch.dict("os.environ", {harness.CAPTURE_ENV: "1"}), \
                mock.patch.object(harness, "checkouts", return_value=[harness.ROOT.resolve(), Path(other).resolve()]):
            with self.assertRaisesRegex(SystemExit, "checkout"):
                harness.require_private_capture("validation", Path(other) / "runs")
        self.assertIn(harness.ROOT.resolve(), harness.checkouts())

    def test_a_separate_clone_is_a_checkout(self):
        with tempfile.TemporaryDirectory() as clone, mock.patch.dict("os.environ", {harness.CAPTURE_ENV: "1"}):
            (Path(clone) / ".git").mkdir()
            with self.assertRaisesRegex(SystemExit, "checkout"):
                harness.require_private_capture("validation", Path(clone) / "out" / "runs")

    def test_a_symlink_in_the_checkout_is_in_the_checkout(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.dict("os.environ", {harness.CAPTURE_ENV: "1"}):
            link = harness.ROOT / "evaluation" / ("private-link-%d" % os.getpid())
            link.symlink_to(d)
            try:
                with self.assertRaisesRegex(SystemExit, "checkout"):
                    harness.require_private_capture("validation", link / "summary.json")
            finally:
                link.unlink()

    def test_outcomes_refuses_a_validation_run_before_printing_anything(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.dict("os.environ", {}, clear=False) as env:
            env.pop(harness.CAPTURE_ENV, None)
            (Path(d) / "manifest.json").write_text(json.dumps({"set": "validation", "jobs": [["validation", "V1"]]}))
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf), mock.patch.object(outcomes, "summarize",
                                                                    side_effect=AssertionError("summarized")):
                with self.assertRaises(SystemExit):
                    outcomes.main(["--run", d, "--out", str(Path(d) / "s.json")])
            self.assertEqual(buf.getvalue(), "")



class Storage(unittest.TestCase):
    """Private output must be inside private storage, as written and as resolved (round 9 of the review)."""

    def setUp(self):
        self.root = tempfile.TemporaryDirectory()
        self.addCleanup(self.root.cleanup)
        self.other = tempfile.TemporaryDirectory()
        self.addCleanup(self.other.cleanup)
        for patcher in (mock.patch.object(harness, "PRIVATE_ROOT", Path(self.root.name)),
                        mock.patch.dict("os.environ", {harness.CAPTURE_ENV: "1"})):
            patcher.start()
            self.addCleanup(patcher.stop)

    def test_inside_private_storage_is_accepted(self):
        harness.require_private_capture("validation", Path(self.root.name) / "runs" / "summary.json")

    def test_a_copied_development_out_path_is_refused(self):
        dev_summary = Path(self.other.name) / "dev-summary.json"     # outside any checkout, read by the fixer
        with self.assertRaisesRegex(SystemExit, "inside private storage"):
            harness.require_private_capture("validation", dev_summary)

    def test_a_symlink_either_way_is_refused(self):
        out_link = Path(self.root.name) / "out"                      # written inside, resolves outside
        out_link.symlink_to(self.other.name)
        in_link = Path(self.other.name) / "in"                       # written outside, resolves inside
        in_link.symlink_to(self.root.name)
        for path in (out_link / "s.json", in_link / "s.json"):
            with self.assertRaisesRegex(SystemExit, "inside private storage", msg=str(path)):
                harness.private_path(path)

    def test_outcomes_refuses_the_copied_path_before_writing(self):
        run = Path(self.root.name) / "validation-run"
        run.mkdir()
        (run / "manifest.json").write_text(json.dumps({"set": "validation", "jobs": [["validation", "V1"]]}))
        dev_summary = Path(self.other.name) / "dev-summary.json"
        dev_summary.write_text("dev")
        with mock.patch.object(outcomes, "summarize", side_effect=AssertionError("summarized")), \
                self.assertRaises(SystemExit):
            outcomes.main(["--run", str(run), "--out", str(dev_summary)])
        self.assertEqual(dev_summary.read_text(), "dev")


class Wrapper(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        patch = mock.patch.object(harness, "PRIVATE_ROOT", Path(self.dir.name))
        patch.start()
        self.addCleanup(patch.stop)

    def run_wrapped(self, argv, stdout=b"", rc=0, stderr_text=b"diagnostic V07 fail\n"):
        seen = {}

        real_run = subprocess.run

        def fake(cmd, cwd=None, env=None, stdout=None, stderr=None, **kw):
            if cmd[:2] == ["git", "worktree"]:                  # the path guard lists the worktrees
                return real_run(cmd, cwd=cwd, **kw)
            seen.update(cmd=cmd, env=env, piped=stdout is subprocess.PIPE)
            stderr.write(stderr_text)
            if stdout is not subprocess.PIPE:
                stdout.write(b"case V07: fail\n")
            return subprocess.CompletedProcess(cmd, rc, stdout=out if stdout is subprocess.PIPE else None)
        out = stdout
        buf = io.StringIO()
        with mock.patch.object(private.subprocess, "run", fake), contextlib.redirect_stdout(buf):
            code = private.main(argv)
        return code, buf.getvalue(), seen

    def test_output_goes_to_an_owner_only_log_and_only_the_status_is_shown(self):
        code, shown, seen = self.run_wrapped(["outcomes", "--run", "r", "--out", "o"])
        self.assertEqual(code, 0)
        self.assertNotIn("V07", shown)
        self.assertEqual(seen["env"][harness.CAPTURE_ENV], "1")
        self.assertEqual(seen["cmd"][1], "-I")
        (log,) = (Path(self.dir.name) / "logs").iterdir()
        self.assertEqual(log.stat().st_mode & 0o777, 0o600)
        self.assertEqual((Path(self.dir.name) / "logs").stat().st_mode & 0o777, 0o700)
        self.assertIn("V07", log.read_text())
        self.assertIn(log.name, shown)

    def test_clients_get_a_private_owner_only_scratch_folder(self):
        with mock.patch.dict("os.environ", {"EVAL_SCRATCH": str(harness.ROOT)}):
            _, _, seen = self.run_wrapped(["grade", "--run", "r"])
        scratch = Path(seen["env"]["EVAL_SCRATCH"])
        self.assertEqual(scratch, Path(self.dir.name).resolve() / "scratch")
        self.assertEqual(scratch.stat().st_mode & 0o777, 0o700)

    def test_keep_decide_shows_its_report_and_nothing_else(self):
        code, shown, seen = self.run_wrapped(["keep", "decide", "--config", "c", "--out", "o"],
                                             stdout=b"Look 1: candidate kept.\n")
        self.assertTrue(seen["piped"])
        self.assertIn("Look 1: candidate kept.", shown)
        self.assertNotIn("V07", shown)

    def test_a_failed_decision_shows_nothing_but_the_status(self):
        code, shown, _ = self.run_wrapped(["keep", "decide"], stdout=b"partial\n", rc=2)
        self.assertEqual(code, 2)
        self.assertNotIn("partial", shown)
        (log,) = (Path(self.dir.name) / "logs").iterdir()
        self.assertIn("partial", log.read_text())

    def test_only_known_scripts_run(self):
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(private.main(["sh", "-c", "true"]), 2)
        self.assertFalse((Path(self.dir.name) / "logs").exists())


if __name__ == "__main__":
    unittest.main()
