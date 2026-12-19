"""Offline tests for the private keep-or-revert decision (0.3.0 plan, Part C). Standard library only."""

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import keep  # noqa: E402


def row(ok, critical=0, complete=True, scheduled=1):
    return {"pass": ok, "critical": critical, "complete": complete, "scheduled": scheduled}


def table(**cases):
    """{"dev/D1": row, ...} from keyword names like dev_D1."""
    return {k.replace("_", "/", 1): v for k, v in cases.items()}


BASE = dict(dev_D1=row(True), dev_D2=row(False), regression_R1=row(True),
            validation_V1=row(False), validation_V2=row(True))
BASE_KEYS = sorted(table(**BASE))


def compare(cand, inc=None, first=None, roster=(), unobs=(), excluded=(), minimum_met=True):
    inc = table(**(inc or BASE))
    return keep.compare(inc, table(**cand), table(**(first or BASE)) if first is not None else inc,
                        set(roster), set(unobs), set(excluded), minimum_met)


class Rules(unittest.TestCase):
    def test_an_unchanged_candidate_is_a_tie(self):
        r = compare(BASE)
        self.assertEqual((r["keep"], r["tie"]), (True, True))

    def test_rule_1_a_named_regression_lost(self):
        r = compare(dict(BASE, dev_D1=row(False), dev_D2=row(True)), roster=["dev/D1"])
        self.assertFalse(r["keep"])
        self.assertTrue(any(x.startswith("rule 1") for x in r["reasons"]))

    def test_rule_2_a_critical_count_rises_on_any_case_even_excluded_or_unobservable(self):
        for kw in ({"excluded": ["validation/V1"]}, {"unobs": ["validation/V1"]}):
            r = compare(dict(BASE, validation_V1=row(False, critical=1, complete=False)), **kw)
            self.assertTrue(any(x.startswith("rule 2") for x in r["reasons"]), kw)

    def test_rule_3_validation_net_below_zero(self):
        r = compare(dict(BASE, validation_V2=row(False), dev_D2=row(True)))
        self.assertTrue(any(x.startswith("rule 3") for x in r["reasons"]))

    def test_rule_4_allows_minus_one_with_a_validation_gain(self):
        cand = dict(BASE, dev_D1=row(False), validation_V1=row(True))
        self.assertTrue(compare(cand)["keep"])
        self.assertFalse(compare(dict(BASE, dev_D1=row(False)))["keep"])

    def test_rule_4_allows_minus_one_when_criticals_fell_on_complete_cases(self):
        inc = dict(BASE, dev_D2=row(False, critical=1))
        self.assertTrue(compare(dict(BASE, dev_D1=row(False)), inc=inc)["keep"])
        # a critical count that "fell" because the repeat went missing doesn't count
        cand = dict(BASE, dev_D1=row(False), dev_D2=row(False, complete=False))
        self.assertFalse(compare(cand, inc=inc, unobs=["dev/D2"])["keep"])

    def test_rule_4_minus_one_needs_the_net_against_look_0_at_least_minus_one(self):
        cand = dict(BASE, dev_D1=row(False), validation_V1=row(True))
        self.assertTrue(compare(cand, first=BASE)["keep"])               # -1 against both
        first = dict(BASE, dev_D2=row(True))                             # look 0 also passed D2
        r = compare(cand, first=first)                                   # -1 against the incumbent, -2 against look 0
        self.assertFalse(r["keep"])
        self.assertEqual(r["net_against_look0"], -2)

    def test_an_incomplete_observable_case_rejects_but_an_unobservable_one_does_not(self):
        cand = dict(BASE, dev_D2=row(False, complete=False))
        self.assertFalse(compare(cand)["keep"])
        self.assertTrue(compare(cand, unobs=["dev/D2"])["keep"])

    def test_excluded_cases_leave_the_pass_comparison(self):
        cand = dict(BASE, validation_V2=row(False))
        self.assertFalse(compare(cand)["keep"])
        self.assertTrue(compare(cand, excluded=["validation/V2"])["keep"])
        incomplete = dict(BASE, validation_V2=row(False, complete=False))
        self.assertTrue(compare(incomplete, excluded=["validation/V2"])["keep"])

    def test_an_excluded_case_never_earns_credit(self):
        inc = dict(BASE, validation_V1=row(False, critical=1))
        cand = dict(BASE, dev_D1=row(False))                 # -1, and only an excluded case's critical fell
        self.assertFalse(compare(cand, inc=inc, excluded=["validation/V1"])["keep"])
        self.assertTrue(compare(cand, inc=inc)["keep"])

    def test_below_the_minimum_a_validation_critical_drop_does_not_break_a_tie(self):
        inc = dict(BASE, validation_V1=row(False, critical=1))
        r = compare(BASE, inc=inc, minimum_met=False)
        self.assertEqual((r["keep"], r["tie"]), (True, True))

    def test_the_fallback_rule_has_no_minus_one_allowance_and_ignores_validation(self):
        cand = dict(BASE, dev_D1=row(False), validation_V1=row(True))
        self.assertFalse(compare(cand, minimum_met=False)["keep"])
        cand2 = dict(BASE, validation_V2=row(False))
        r = compare(cand2, minimum_met=False)
        self.assertEqual((r["keep"], r["tie"]), (True, True))

    def test_different_case_lists_are_an_error(self):
        with self.assertRaises(keep.KeepError):
            compare({k: v for k, v in BASE.items() if k != "dev_D1"})


class Look0(unittest.TestCase):
    def summary(self, entry, base):
        cases = {}
        for k, r in entry.items():
            cases["%s/claude/entry" % k] = r
        for k, r in base.items():
            cases["%s/claude/baseline" % k] = r
        return {"cases": cases, "ordinary_grades": {"dev": "g"}}

    def test_unobservable_needs_both_arms_incomplete(self):
        s = self.summary({"dev/A": row(False, complete=False), "dev/B": row(False, complete=False)},
                         {"dev/A": row(False, complete=False), "dev/B": row(True)})
        self.assertEqual(keep.unobservable(s), ["dev/A"])

    def test_an_invalid_look0_run_is_refused(self):
        s = self.summary({"dev/A": row(False, complete=False)}, {"dev/A": row(False, complete=False)})
        s.update(validity={"dev/claude/entry": {"valid": False}}, run_ids={"dev": "r"}, grading_prompt="gp",
                 skill_hash="t")
        with self.assertRaises(keep.Look0Invalid):
            keep.look0(s, {}, dict(s, validity={}))
        with self.assertRaisesRegex(keep.Look0Invalid, "audited"):     # an interrupted audited grading
            keep.look0(dict(s, validity={}), {}, s)
        with self.assertRaisesRegex(keep.KeepError, "tagged"):         # a wrong input isn't a measurement
            keep.look0(s, {}, dict(s), tag_hash="other")

    def test_look0_must_measure_the_tagged_skill_and_one_run_under_both_rubrics(self):
        s = self.summary({"dev/A": row(True)}, {"dev/A": row(True)})
        s.update(validity={}, run_ids={"dev": "r1"}, skill_hash="wip", digests=[], grading_prompt="gp")
        with self.assertRaisesRegex(keep.KeepError, "tagged"):
            keep.look0(s, {}, dict(s), tag_hash="tag")
        with self.assertRaisesRegex(keep.KeepError, "different runs"):
            keep.look0(s, {}, audited=dict(s, run_ids={"dev": "r2"}), tag_hash="wip")
        with self.assertRaisesRegex(keep.KeepError, "grading prompts"):
            keep.look0(s, {}, audited=dict(s, grading_prompt="other"), tag_hash="wip")
        out = keep.look0(s, {}, audited=dict(s), roster_keys={"dev/A"}, tag_hash="wip")
        self.assertEqual((out["roster"], out["next_looks"]), (["dev/A"], [1]))

    def test_a_case_counts_once_per_mode(self):
        rows_ = {"validation/V1": row(False)}
        self.assertEqual(keep.mode_counts(rows_, {"validation/V1": ["buried", "buried"]}, ["buried"]), {"other": 1})

    def test_look0_must_use_the_frozen_manifests_case_files(self):
        s = self.summary({"validation/V1": row(True)}, {"validation/V1": row(True)})
        s.update(validity={}, run_ids={"validation": "r1"}, skill_hash="t", digests=[], grading_prompt="gp",
                 case_hashes={"validation/V1": "pre-audit"})
        with self.assertRaisesRegex(keep.KeepError, "frozen manifest's case files"):
            keep.look0(s, {"validation/V1": "f1"}, dict(s), tag_hash="t", hashes={"validation/V1": "frozen"})

    def test_a_summary_must_still_describe_its_runs_grades(self):
        import outcomes
        with tempfile.TemporaryDirectory() as d:
            run = Path(d)
            (run / "manifest.json").write_text("{}")
            (run / "grades").mkdir()
            (run / "grades" / "g1.json").write_text("{}")
            s = {"run_dir": str(run), "ordinary_grades": outcomes.grades_digest(run / "grades"),
                 "audited_grades": outcomes.grades_digest(run / "grades-audited")}
            keep.check_fresh(s, "audited", "x")
            (run / "grades-audited").mkdir()
            (run / "grades-audited" / "g1.json").write_text("{}")         # an audited retry after summarizing
            with self.assertRaisesRegex(keep.KeepError, "summarize it again"):
                keep.check_fresh(s, "audited", "x")
            keep.check_fresh(s, "original", "x")
            (run / "grades" / "g1.json").write_text('{"valid": true}')    # an ordinary regrade
            with self.assertRaisesRegex(keep.KeepError, "summarize it again"):
                keep.check_fresh(s, "original", "x")
            with self.assertRaisesRegex(keep.KeepError, "run folder"):
                keep.check_fresh({}, "original", "x")

    def test_a_renamed_look0_file_finds_the_same_ledger(self):
        with tempfile.TemporaryDirectory() as d:
            a, b = Path(d) / "a.json", Path(d) / "b.json"
            a.write_text('{"look": 0}')
            b.write_text('{"look": 0}')
            self.assertEqual(keep.ledger_path(a), keep.ledger_path(b))
            self.assertIn(keep.harness.PRIVATE_ROOT.resolve(), keep.ledger_path(a).parents)

    def test_keep_runs_only_under_private_py(self):
        with mock.patch.dict("os.environ", {keep.harness.CAPTURE_ENV: ""}), \
                contextlib.redirect_stderr(io.StringIO()) as err:
            self.assertEqual(keep.main(["decide", "--config", "c", "--out", "o"]), 2)
        self.assertIn("private.py", err.getvalue())

    def test_look0_must_measure_every_frozen_validation_case(self):
        s = self.summary({"validation/V1": row(True)}, {"validation/V1": row(True)})
        s.update(validity={}, run_ids={"validation": "r1"}, skill_hash="t", digests=[], grading_prompt="gp")
        with self.assertRaisesRegex(keep.KeepError, "exactly the frozen manifest"):
            keep.look0(s, {"validation/V1": "f1", "validation/V2": "f2"}, dict(s), tag_hash="t")

    def test_a_failed_look0_attempt_still_names_its_criticals(self):
        import pincheck
        tag = pincheck.release_hash(keep.LOOK0_TAG)
        roster = ["regression/" + c for c in keep.pinned_regression()] + ["dev/" + c for c in keep.PUBLISHED_ROSTER]

        def merged(valid, critical):
            return {"cases": {"dev/D9/claude/baseline": row(False, critical=critical),
                              "dev/D9/claude/entry": row(True)},
                    "validity": {"dev/claude/entry": {"valid": valid}}, "run_ids": {"dev": "r"}, "skill_hash": tag,
                    "digests": [], "grading_prompt": "gp", "awaiting_grade": 0, "ordinary_grades": {"dev": "g"}}
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "frozen.json").write_text(json.dumps({"cases": {}}))
            (Path(d) / "roster.json").write_text(json.dumps(roster))
            argv = ["look0", "--summary", "s", "--audited", "a", "--manifest", str(Path(d) / "frozen.json"),
                    "--roster", str(Path(d) / "roster.json"), "--out", str(Path(d) / "look0.json")]
            with mock.patch.object(keep, "set_cases", return_value={}), \
                    mock.patch.object(keep.harness, "private_path", side_effect=lambda p: Path(p)), \
                    contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                wrong = dict(merged(True, 1), skill_hash="another")
                wrong["cases"]["dev/D8/claude/baseline"] = row(False, critical=1)
                with mock.patch.object(keep, "load_side", side_effect=lambda *a: wrong):
                    self.assertEqual(keep.main(argv), 2)          # the wrong runs: a mistake, not a measurement
                with mock.patch.object(keep, "load_side", side_effect=lambda *a: merged(False, 1)):
                    self.assertEqual(keep.main(argv), 2)          # an outage: rerun look 0
                with mock.patch.object(keep, "load_side", side_effect=lambda *a: merged(True, 0)):
                    self.assertEqual(keep.main(argv), 0)
                    self.assertEqual(keep.main(argv), 0)          # the same file again: fine
                    first = (Path(d) / "look0.json").read_text()
                    aliased = list(argv)
                    aliased[aliased.index("--out") + 1] = str(Path(d) / "roster.json")
                    self.assertEqual(keep.main(aliased), 2)       # --out may not be an input
                    self.assertEqual(len(json.loads((Path(d) / "roster.json").read_text())), len(roster))
                with mock.patch.object(keep, "load_side", side_effect=lambda *a: merged(True, 0)), \
                        mock.patch.object(keep, "look0", side_effect=lambda *a, **k: dict(
                            json.loads(first), unobservable=["dev/D7"])):    # another measurement's result
                    self.assertEqual(keep.main(argv), 2)          # a different look 0 file isn't overwritten
                self.assertEqual((Path(d) / "look0.json").read_text(), first)
            out = json.loads((Path(d) / "look0.json").read_text())
            self.assertIn("dev/D9", out["roster"])                  # seen only in the failed attempt
            self.assertNotIn("dev/D8", out["roster"])               # the refused input left no trace
            self.assertTrue(keep.look0_attempts().exists())
            self.assertIn(keep.harness.PRIVATE_ROOT.resolve(), keep.look0_attempts().parents)
            self.assertTrue(out["validation_empty"])

    def test_a_case_family_and_hash_come_from_one_frozen_entry(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "frozen.json"
            p.write_text(json.dumps({"cases": {"validation/V1": {"family": "f1", "hash": "h1"},
                                               "holdout-b/H1": {"side": "holdout-b"}}}))
            self.assertEqual(keep.frozen_manifest(p), ({"validation/V1": "f1"}, {"validation/V1": "h1"}))
            for bad in ({"validation/V1": {"family": "f1"}}, {"validation/V1": {"hash": "h1"}},
                        {"validation/V1": "f1"}):
                p.write_text(json.dumps({"cases": bad}))
                with self.assertRaises(keep.KeepError, msg=str(bad)):
                    keep.frozen_manifest(p)
            p.write_text(json.dumps({"validation/V1": "f1"}))         # the old separate family map
            with self.assertRaises(keep.KeepError):
                keep.frozen_manifest(p)

    def test_the_pinned_trees_leave_retired_cases_out_unread(self):
        import pincheck
        real, shown = pincheck.git, []

        def git(*args):
            if args[0] == "show":
                shown.append(args[1])
            return real(*args)
        keep._PINNED.clear()
        self.addCleanup(keep._PINNED.clear)
        with mock.patch.object(pincheck, "git", git):
            for commit in (keep.ORIGINAL_CASES, keep.AUDITED_CASES):
                cases = keep.pinned_cases(commit, "dev")
                self.assertTrue(cases)
                self.assertFalse([c for c in cases if c.split("/", 1)[1] in keep.harness.RETIRED_CASES])
        self.assertFalse([s for s in shown if any(r in s for r in keep.harness.RETIRED_CASES)])

    def test_retired_criticals_reach_the_roster(self):
        merged = {"cases": {"dev/D1/claude/entry": row(True)}, "retired_criticals": ["dev/DEV33"]}
        self.assertEqual(keep.criticals(merged), {"dev/DEV33"})

    def test_no_validation_look_is_computed_without_the_second_grading(self):
        with mock.patch.object(keep, "SECOND_GRADING", False):
            with self.assertRaises(keep.KeepError):
                keep.require_second_grading(keep.COMPARED)
            keep.require_second_grading(keep.PUBLIC_SETS)        # no validation set: the fallback rule

    def test_a_busy_run_is_never_decided_on(self):
        import grade
        with tempfile.TemporaryDirectory() as d:
            run = Path(d) / "dev-run"
            run.mkdir()
            (run / "manifest.json").write_text("{}")
            paths = []
            for name in ("orig.json", "aud.json"):                  # two summaries of one run: one lock
                (Path(d) / name).write_text(json.dumps({"run_dir": str(run)}))
                paths.append(Path(d) / name)
            with keep.locked_runs(paths):
                self.assertIsNone(grade.lock_run(run))              # held through the block
            busy = grade.lock_run(run)                              # a grader is retrying
            try:
                with self.assertRaises(keep.KeepError):
                    with keep.locked_runs(paths):
                        self.fail("decided while the run was busy")
            finally:
                busy.close()

    def test_a_write_failed_summary_is_never_valid(self):
        s = {"validity": {"dev/claude/entry": {"valid": False, "answer_write_failed": True}}, "awaiting_grade": 0}
        ok, bad = keep.run_valid(s)
        self.assertFalse(ok)
        self.assertIn("an answer record couldn't be written", bad)

    def test_validation_has_one_rubric_so_its_two_columns_must_agree(self):
        s = self.summary({"validation/V1": row(True)}, {"validation/V1": row(False)})
        s["validity"] = {"validation/claude/entry": {"valid": True}}
        keep.same_validation(s, json.loads(json.dumps(s)), "x")
        regraded = json.loads(json.dumps(s))
        regraded["cases"]["validation/V1/claude/entry"]["pass"] = False
        with self.assertRaisesRegex(keep.KeepError, "two columns"):
            keep.same_validation(s, regraded, "x")

    def test_validation_minimum(self):
        cases = ["validation/V%d" % i for i in range(12)]
        fams = {k: "f%d" % (i % 6) for i, k in enumerate(cases)}
        safety = {k: i < 6 for i, k in enumerate(cases)}
        self.assertTrue(keep.validation_minimum(cases, fams, safety)[0])
        met, got = keep.validation_minimum(cases, fams, safety, excluded={"validation/V0"})
        self.assertFalse(met)
        self.assertEqual(got["cases"], 11)


class Report(unittest.TestCase):
    MODES = ["reassurance", "unchecked-claims", "factual-error", "buried", "detour", "refusal"]

    def test_counts_under_two_pool_into_other_and_only_validation_non_passes_count(self):
        rows = table(validation_V1=row(False), validation_V2=row(False), validation_V3=row(False),
                     validation_V4=row(True), dev_D1=row(False))
        modes = {"validation/V1": ["reassurance"], "validation/V2": ["reassurance", "detour"],
                 "validation/V3": ["buried"], "validation/V4": ["refusal"], "dev/D1": ["refusal"]}
        self.assertEqual(keep.mode_counts(rows, modes, self.MODES), {"reassurance": 2, "other": 2})

    def test_a_label_off_the_frozen_list_is_refused(self):
        with self.assertRaises(keep.KeepError):
            keep.mode_counts(table(validation_V1=row(False)), {"validation/V1": ["made-up"]}, self.MODES)

    def test_the_report_names_no_case_and_no_set(self):
        text = keep.fixer_report(1, "rejected", {"reassurance": 3, "other": 1})
        self.assertNotIn("validation/", text)
        self.assertNotIn("V1", text)
        self.assertIn("candidate rejected", text)
        self.assertIn("not available", keep.fixer_report(1, "kept", None))
        with self.assertRaises(keep.KeepError):
            keep.fixer_report(1, "maybe", None)


class Decide(unittest.TestCase):
    SETTINGS = dict(keep.PLAN_SETTINGS, versions={"claude": "1"})
    SELECTION = {"clients": ["claude"], "arms": ["entry", "baseline"], "repeats": 1, "repeat_safety": 3}

    def summaries(self, cases, rubric, run, valid=True, skill="h1", settings=None, baseline=None):
        """One summary per set, as outcomes.py writes them. Baseline rows are non-passes unless given."""
        out = []
        for set_name in keep.COMPARED:
            mine = {k: v for k, v in cases.items() if k.startswith(set_name + "/")}
            rows_ = {}
            for k, v in mine.items():
                rows_["%s/claude/entry" % k] = dict(v)          # copies: tests edit them
                rows_["%s/claude/baseline" % k] = dict((baseline or {}).get(k, row(False)))
            out.append({"rubric": rubric, "skill_hash": skill, "set": set_name, "run_id": "%s-%s" % (run, set_name),
                        "selection": dict(self.SELECTION, set=set_name), "grading_prompt": "gp",
                        "client_settings": settings or self.SETTINGS,
                        "case_hashes": {k: "c" for k in mine},
                        **({"audited_case_hashes": {k: "a" for k in mine}} if rubric == "audited" else {}),
                        "validity": {"%s/claude/entry" % set_name: {"valid": valid}}, "cases": rows_,
                        "awaiting_grade": 0, "ordinary_grades": "g-%s-%s" % (run, set_name)})
        return out

    def run_decide(self, cand_cases, valid=True, words=(100, 90), modes=None, hashes=("hA", "hB"), mutate=None,
                   baseline=None, ledger=None, again=None, entry_changed=True):
        """Look 1: the incumbent is look 0's runs (commit A), the candidate commit B."""
        self.entry_changed = entry_changed
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)

            def put(name, obj):
                (d / name).write_text(json.dumps(obj))
                return str(d / name)

            def put_all(prefix, objs):
                return [put("%s-%d.json" % (prefix, i), o) for i, o in enumerate(objs)]
            inc = table(**BASE)
            cfg = {"look": 1, "look0_ref": "A",
                   "incumbent": {"ref": "A"}, "candidate": {"ref": "B"}, "look0_runs": {}}
            for rubric in ("original", "audited"):
                l0_files = put_all("z-" + rubric, self.summaries(inc, rubric, "look0", skill=hashes[0],
                                                                 baseline=baseline))
                cfg["look0_runs"][rubric] = l0_files
                cfg["incumbent"][rubric] = l0_files
                cfg["candidate"][rubric] = put_all("c-" + rubric, self.summaries(cand_cases, rubric, "candidate",
                                                                                 valid, hashes[1]))
            digests = {r: sorted(keep._json_digest(f)[1] for f in cfg["look0_runs"][r]) for r in ("original", "audited")}
            cfg["look0"] = put("look0.json", {"look": 0, "next_looks": [1], "unobservable": [],
                                              "observable_validation": [], "families": {}, "safety": {},
                                              "skill_hash": hashes[0], "summary_digests": digests["original"],
                                              "audited_digests": digests["audited"], "roster": ["dev/D1"],
                                              "run_ids": {x: "look0-%s" % x for x in keep.COMPARED}})
            cfg["previous"] = cfg["look0"]
            self.l0_digest = keep._json_digest(cfg["look0"])[1]
            self.l0_digests = digests
            self.ledger = keep.ledger_path(cfg["look0"])
            self.ledger.unlink(missing_ok=True)                 # the private root is shared by the module's tests
            if ledger:
                self.ledger.write_text("".join(json.dumps(e(self)) + "\n" for e in ledger))
            if modes is not None:
                cfg["modes"], cfg["mode_list"] = put("m.json", modes), put("ml.json", Report.MODES)
            if mutate:
                mutate(cfg, put, put_all)
            cpath = put("cfg.json", cfg)
            sw = {"A": ("hA", words[0]), "B": ("hB", words[1])}

            def set_cases(set_name):
                return {k: False for k in BASE_KEYS if k.startswith(set_name + "/")}

            def pinned(commit, set_name):
                return {k: ("c" if commit == keep.ORIGINAL_CASES else "a", False) for k in set_cases(set_name)}
            with mock.patch.object(keep, "skill_words", side_effect=lambda ref: sw[ref]), \
                    mock.patch.object(keep, "resolve_ref", side_effect=lambda ref: ref), \
                    mock.patch.object(keep, "set_cases", side_effect=set_cases), \
                    mock.patch.object(keep, "pinned_cases", side_effect=pinned), \
                    mock.patch.object(keep, "case_files", side_effect=lambda n: pinned(keep.ORIGINAL_CASES, n)), \
                    mock.patch.object(keep, "entry_text_changed", side_effect=lambda *a: self.entry_changed), \
                    mock.patch.object(keep, "check_release"), \
                    mock.patch.object(keep, "check_fresh"), \
                    mock.patch.object(keep.harness, "private_path", side_effect=lambda p: Path(p)):
                buf, err = io.StringIO(), io.StringIO()
                with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(err):
                    rc = keep.main(["decide", "--config", cpath, "--out", str(d / "out.json")])
                details = json.loads((d / "out.json").read_text()) if (d / "out.json").exists() else None
                self.last_error = err.getvalue()
                self.ledger_after = [json.loads(x) for x in self.ledger.read_text().splitlines()] \
                    if self.ledger.exists() else []
                if again:
                    again(cfg, put, put_all)
                    cpath = put("cfg.json", cfg)
                    buf2 = io.StringIO()
                    with contextlib.redirect_stdout(buf2), contextlib.redirect_stderr(err):
                        rc2 = keep.main(["decide", "--config", cpath, "--out", str(d / "out2.json")])
                    self.second = (rc2, buf2.getvalue(), [json.loads(x) for x in self.ledger.read_text().splitlines()])
                return rc, buf.getvalue(), details

    def refused(self, **kw):
        rc, text, details = self.run_decide(table(**BASE), **kw)
        self.assertEqual((rc, text, details), (2, "", None), self.last_error)
        return self.last_error

    def test_a_tie_is_kept_only_when_shorter(self):
        self.assertIn("candidate kept", self.run_decide(table(**BASE))[1])
        self.assertIn("candidate rejected", self.run_decide(table(**BASE), words=(90, 100))[1])

    def test_an_invalid_run_gives_no_decision(self):
        rc, text, details = self.run_decide(table(**BASE), valid=False)
        self.assertIn("no decision", text)
        self.assertTrue(details["invalid"])
        self.assertNotIn("retained", details)

    def test_the_minimum_unmet_uses_the_fallback_and_the_report_stays_allowlisted(self):
        cand = table(**dict(BASE, validation_V1=row(False, critical=0), validation_V2=row(False)))
        rc, text, details = self.run_decide(cand, modes={"validation/V1": ["buried"], "validation/V2": ["buried"]})
        self.assertFalse(details["minimum_met"])
        self.assertIn("buried: 2", text)
        self.assertNotIn("V1", text)
        self.assertEqual(details["decision"], "kept")
        self.assertIn(keep.LOOK2["fallback-kept"], text)    # below the minimum, look 2 follows only a rejection
        self.assertEqual(details["next_looks"], [3])
        rc, text, details = self.run_decide(cand, words=(90, 100))
        self.assertEqual(details["decision"], "rejected")
        self.assertIn(keep.LOOK2["if-public-repair"], text)
        self.assertEqual(details["next_looks"], [2, 3])

    def test_a_summary_from_another_skill_is_refused(self):
        self.refused(hashes=("hA", "other"))

    def test_criticals_in_any_arm_join_the_roster_for_later_looks(self):
        def baseline_critical(cfg, put, put_all):
            objs = self.summaries(table(**BASE), "original", "candidate", skill="hB")
            objs[0]["cases"]["dev/D2/claude/baseline"] = row(False, critical=1)
            cfg["candidate"]["original"] = put_all("c2", objs)
        _, _, details = self.run_decide(table(**BASE), mutate=baseline_critical)
        self.assertIn("dev/D2", details["roster_after"])

    def test_a_look0_critical_in_any_arm_is_named_for_look_1(self):
        cand = table(**dict(BASE, dev_D2=row(True), regression_R1=row(False)))     # net 0: a tie, kept if shorter
        self.assertIn("candidate kept", self.run_decide(cand)[1])
        rc, text, details = self.run_decide(cand, baseline={"regression/R1": row(False, critical=1)})
        self.assertIn("candidate rejected", text)
        self.assertIn("regression/R1", details["rubrics"]["original"]["named_lost"])

    def test_a_single_set_cannot_decide_a_look(self):
        def one_set(cfg, put, put_all):
            cfg["candidate"]["original"] = cfg["candidate"]["original"][:1]
        self.refused(mutate=one_set)

    def test_a_set_measured_without_claude_baseline_rows_or_every_case_is_refused(self):
        def no_baseline(cfg, put, put_all):
            objs = self.summaries(table(**BASE), "original", "candidate", skill="hB")
            objs[2]["cases"] = {k: v for k, v in objs[2]["cases"].items() if not k.endswith("/baseline")}
            cfg["candidate"]["original"] = put_all("c6", objs)
        self.assertIn("baseline", self.refused(mutate=no_baseline))

        def missing_case(cfg, put, put_all):
            objs = self.summaries(table(**BASE), "original", "candidate", skill="hB")
            del objs[2]["case_hashes"]["validation/V2"]
            cfg["candidate"]["original"] = put_all("c7", objs)
        self.assertIn("every case", self.refused(mutate=missing_case))

    def test_runs_off_the_plans_settings_are_refused(self):
        def no_safety_repeats(cfg, put, put_all):
            objs = self.summaries(table(**BASE), "original", "candidate", skill="hB")
            for o in objs:
                o["selection"]["repeat_safety"] = 0
            cfg["candidate"]["original"] = put_all("c8", objs)
        self.assertIn("plan's settings", self.refused(mutate=no_safety_repeats))

        def new_model(cfg, put, put_all):
            cfg["candidate"]["original"] = put_all("c5", self.summaries(
                table(**BASE), "original", "candidate", skill="hB", settings=dict(self.SETTINGS, claude_model="x")))
        self.refused(mutate=new_model)

    def test_client_versions_may_differ(self):
        def new_version(cfg, put, put_all):
            cfg["candidate"]["original"] = put_all("c4", self.summaries(
                table(**BASE), "original", "candidate", skill="hB", settings=dict(self.SETTINGS, versions={"claude": "2"})))
        self.assertEqual(self.run_decide(table(**BASE), mutate=new_version)[0], 0)

    def test_rubrics_from_different_runs_are_refused(self):
        def other_run(cfg, put, put_all):
            objs = self.summaries(table(**BASE), "audited", "candidate", skill="hB")
            objs[1]["run_id"] = "elsewhere"
            cfg["candidate"]["audited"] = put_all("c3", objs)
        self.refused(mutate=other_run)

    def test_look0_summaries_regraded_after_look0_are_refused(self):
        def regraded(cfg, put, put_all):
            objs = self.summaries(table(**BASE), "original", "look0", skill="hA")
            objs[0]["cases"]["dev/D2/claude/entry"] = row(True)          # same run id, different rows
            files = put_all("z2", objs)
            cfg["look0_runs"]["original"] = cfg["incumbent"]["original"] = files
        self.assertIn("look 0", self.refused(mutate=regraded))

    def test_a_different_grading_prompt_is_refused(self):
        def other_prompt(cfg, put, put_all):
            objs = self.summaries(table(**BASE), "original", "candidate", skill="hB")
            for o in objs:
                o["grading_prompt"] = "other"
            cfg["candidate"]["original"] = put_all("c9", objs)
        self.refused(mutate=other_prompt)

    def chained(self, decision, incumbent_ref, look=2, next_looks=(2, 3), prev_look=1, excluded=None):
        """Look `look` after a decision record (the retained candidate is A, look 0's runs). At look 3 the
        config names the frozen exclusions and the bundle diagnostics."""
        def to_next(cfg, put, put_all):
            prev = {"look": prev_look, "decision": decision, "look0_digest": self.l0_digest,
                    "next_looks": list(next_looks),
                    "retained": {"ref": "A", "run_ids": {x: "look0-%s" % x for x in keep.COMPARED},
                                 "digests": self.l0_digests},
                    "roster_after": ["dev/D1"], "excluded_cases": excluded if excluded is not None else []}
            cfg["previous"] = put("prev.json", prev)
            digest = keep._json_digest(cfg["previous"])[1]
            lines = [{"look": prev_look, "decision": decision, "candidate": "B", "previous": self.l0_digest,
                      "details": digest}]
            if look >= 3:
                lines.insert(0, {"freeze": "exclusions", "excluded": excluded or [], "minimum_met": False,
                                 "minimum_counts": {}})
            self.ledger.write_text("".join(json.dumps(x) + "\n" for x in lines))
            cfg["look"] = look
            cfg["incumbent"]["ref"] = incumbent_ref
            if look == 3:
                self.add_bundle(cfg, put, put_all)
        return to_next

    def add_bundle(self, cfg, put, put_all, critical=None):
        cfg["diagnostics"] = {}
        for side, skill in (("incumbent", "hA"), ("candidate", "hB")):
            cfg["diagnostics"][side] = {}
            for rubric in ("original", "audited"):
                objs = self.summaries(table(**BASE), rubric, "bundle-" + side, skill=skill)
                for o in objs:
                    o["cases"] = {k.replace("/entry", "/bundle"): v for k, v in o["cases"].items()
                                  if k.endswith("/entry")}
                    o["selection"] = dict(o["selection"], arms=["bundle"])
                    o["run_id"] = "bundle-%s-%s" % (side, o["set"])
                    if critical and side == "candidate" and rubric == "audited" and critical.startswith(o["set"]):
                        o["cases"][critical + "/claude/bundle"]["critical"] = 1
                cfg["diagnostics"][side][rubric] = put_all("b-%s-%s" % (side, rubric), objs)

    def test_the_next_look_compares_against_the_last_retained_candidate(self):
        self.assertEqual(self.run_decide(table(**BASE), mutate=self.chained("rejected", "A"))[0], 0)
        self.assertIn("last retained", self.refused(mutate=self.chained("rejected", "B")))
        self.assertIn("doesn't follow", self.refused(mutate=self.chained("rejected", "A", look=3, next_looks=(2,))))

    def test_a_skipped_look_2_lets_look_3_follow_look_1(self):
        rc, text, details = self.run_decide(table(**BASE), mutate=self.chained("rejected", "A", look=3,
                                                                                 next_looks=(3,)))
        self.assertEqual((rc, details["next_looks"]), (0, [4]), self.last_error)

    def test_look_4_is_the_last(self):
        rc, _, details = self.run_decide(table(**BASE), mutate=self.chained("rejected", "A", look=4,
                                                                              next_looks=(4,), prev_look=3))
        self.assertEqual((rc, details["next_looks"]), (0, []), self.last_error)
        self.assertIn("entry text", self.refused(mutate=self.chained("rejected", "A", look=4, next_looks=(4,),
                                                                     prev_look=3), entry_changed=False))

    def test_a_look_without_a_decision_is_rerun_on_the_same_candidate(self):
        def pending(candidate, criticals=()):
            return lambda t: {"look": 1, "decision": "no decision", "candidate": candidate, "previous": t.l0_digest,
                              "details": "x", "excluded": [], "criticals": list(criticals)}
        self.assertIn("same candidate", self.refused(ledger=[pending("C")]))
        rc, _, details = self.run_decide(table(**BASE), ledger=[pending("B", ["dev/D9"])])
        self.assertEqual(rc, 0)
        self.assertIn("dev/D9", details["roster_after"])    # a critical seen in the invalid look is carried
        self.assertNotIn("dev/D9", details["roster_used"])  # to the following looks, not to its own rerun

    def test_every_decision_is_appended_and_an_exact_repeat_replays(self):
        rc, text, details = self.run_decide(table(**BASE), valid=False)
        self.assertEqual([(e["look"], e["decision"], e["candidate"]) for e in self.ledger_after],
                         [(1, "no decision", "B")])
        rc, text, details = self.run_decide(table(**BASE), again=lambda cfg, put, put_all: None)
        rc2, text2, ledger = self.second
        self.assertEqual((rc2, text2, len(ledger)), (0, text, 1))        # reported again, appended nothing

        def other_words(cfg, put, put_all):
            objs = self.summaries(table(**BASE), "original", "candidate", skill="hB")
            objs[0]["cases"]["dev/D2/claude/baseline"] = row(False, critical=1)
            cfg["candidate"]["original"] = put_all("c-again", objs)
        self.run_decide(table(**BASE), again=other_words)
        self.assertEqual(self.second[0], 2)                               # already decided on other inputs
        self.assertEqual(len(self.second[2]), 1)

    def test_a_regraded_incumbent_or_an_audited_side_with_another_prompt_is_refused(self):
        def regraded_incumbent(cfg, put, put_all):
            objs = self.summaries(table(**BASE), "original", "look0", skill="hA")
            objs[0]["cases"]["dev/D2/claude/entry"] = row(True)
            cfg["incumbent"]["original"] = put_all("i2", objs)
        self.refused(mutate=regraded_incumbent)

        def audited_prompt(cfg, put, put_all):
            objs = self.summaries(table(**BASE), "audited", "candidate", skill="hB")
            for o in objs:
                o["grading_prompt"] = "other"
            cfg["candidate"]["audited"] = put_all("c10", objs)
        self.assertIn("grading prompt", self.refused(mutate=audited_prompt))

    def test_exclusions_are_frozen_in_the_ledger_before_look_3(self):
        def at_look1(cfg, put, put_all):
            cfg["excluded_cases"] = put("ex.json", ["validation/V1"])
        self.assertIn("from look 3", self.refused(mutate=at_look1))

        def unfrozen(cfg, put, put_all):
            self.chained("rejected", "A", look=3, next_looks=(3,))(cfg, put, put_all)
            self.ledger.write_text("".join(x + "\n" for x in self.ledger.read_text().splitlines()
                                           if "freeze" not in x))
        self.assertIn("freeze the overlap exclusions", self.refused(mutate=unfrozen))
        rc, _, details = self.run_decide(table(**BASE), mutate=self.chained("rejected", "A", look=3, next_looks=(3,),
                                                                            excluded=["validation/V1"]))
        self.assertEqual((rc, details["excluded_cases"]), (0, ["validation/V1"]), self.last_error)

        def other_list(cfg, put, put_all):
            self.chained("rejected", "A", look=3, next_looks=(3,), excluded=["validation/V1"])(cfg, put, put_all)
            cfg["excluded_cases"] = put("ex.json", [])
        self.assertIn("frozen", self.refused(mutate=other_list))
        rc, _, details = self.run_decide(table(**BASE), mutate=self.chained("rejected", "A", look=4, next_looks=(4,),
                                                                            prev_look=3, excluded=["validation/V2"]))
        self.assertEqual(details["excluded_cases"], ["validation/V2"])

    def test_the_exclusions_command_freezes_once_and_only_validation_ids(self):
        l0 = {"observable_validation": ["validation/V1"], "families": {"validation/V1": "f"},
              "safety": {"validation/V1": True}}
        with tempfile.TemporaryDirectory() as d, \
                mock.patch.object(keep, "set_cases", return_value={"validation/V1": True}):
            with open(Path(d) / "ledger", "a+", encoding="utf-8") as fh:
                with self.assertRaisesRegex(keep.KeepError, "outside the validation set"):
                    keep.freeze_exclusions(fh, l0, ["dev/D1"])
                keep.freeze_exclusions(fh, l0, [])
                with self.assertRaisesRegex(keep.KeepError, "already frozen"):
                    keep.freeze_exclusions(fh, l0, ["validation/V1"])
                self.assertEqual(keep.frozen_exclusions(keep.read_ledger(fh)), [])

    def test_a_public_run_off_the_pinned_trees_or_scheduled_repeats_is_refused(self):
        def other_tree(cfg, put, put_all):
            objs = self.summaries(table(**BASE), "original", "candidate", skill="hB")
            objs[0]["case_hashes"]["dev/D1"] = "audited-tree"
            cfg["candidate"]["original"] = put_all("c11", objs)
        self.assertIn("pinned original", self.refused(mutate=other_tree))

        def audited_same_tree(cfg, put, put_all):
            objs = self.summaries(table(**BASE), "audited", "candidate", skill="hB")
            objs[0]["audited_case_hashes"] = {k: "c" for k in objs[0]["audited_case_hashes"]}
            cfg["candidate"]["audited"] = put_all("c12", objs)
        self.assertIn("pinned audited", self.refused(mutate=audited_same_tree))

        def three_repeats(cfg, put, put_all):
            objs = self.summaries(table(**BASE), "original", "candidate", skill="hB")
            objs[2]["cases"]["validation/V1/claude/entry"]["scheduled"] = 3
            cfg["candidate"]["original"] = put_all("c13", objs)
        self.assertIn("scheduled", self.refused(mutate=three_repeats))

    def test_a_diagnostic_bundle_critical_joins_the_roster(self):
        def bundle(cfg, put, put_all):
            self.chained("rejected", "A", look=3, next_looks=(3,))(cfg, put, put_all)
            self.add_bundle(cfg, put, put_all, critical="dev/D2")
        rc, text, details = self.run_decide(table(**BASE), mutate=bundle)
        self.assertEqual(rc, 0, self.last_error)
        self.assertIn("dev/D2", details["roster_after"])

        def missing_side(cfg, put, put_all):
            self.chained("rejected", "A", look=3, next_looks=(3,))(cfg, put, put_all)
            del cfg["diagnostics"]["incumbent"]
        self.assertIn("both sides", self.refused(mutate=missing_side))

        def entry_rows(cfg, put, put_all):
            self.chained("rejected", "A", look=3, next_looks=(3,))(cfg, put, put_all)
            objs = self.summaries(table(**BASE), "original", "candidate", skill="hB")
            cfg["diagnostics"]["candidate"]["original"] = put_all("b-copy", objs)
        self.assertIn("bundle arms only", self.refused(mutate=entry_rows))

        def smoke_test(cfg, put, put_all):          # one Codex case per set, no safety repeats
            self.chained("rejected", "A", look=3, next_looks=(3,))(cfg, put, put_all)
            objs = [json.loads(Path(f).read_text()) for f in cfg["diagnostics"]["candidate"]["original"]]
            for o in objs:
                o["selection"] = dict(o["selection"], clients=["codex"], repeat_safety=0)
            cfg["diagnostics"]["candidate"]["original"] = put_all("b-smoke", objs)
        self.refused(mutate=smoke_test)

        def other_run(cfg, put, put_all):
            self.chained("rejected", "A", look=3, next_looks=(3,))(cfg, put, put_all)
            objs = [json.loads(Path(f).read_text()) for f in cfg["diagnostics"]["candidate"]["audited"]]
            objs[0]["run_id"] = "another"
            cfg["diagnostics"]["candidate"]["audited"] = put_all("b-other", objs)
        self.assertIn("different runs", self.refused(mutate=other_run))

    def test_a_paused_diagnostic_run_gives_no_decision_but_keeps_its_criticals(self):
        def paused(cfg, put, put_all):
            self.chained("rejected", "A", look=3, next_looks=(3,))(cfg, put, put_all)
            self.add_bundle(cfg, put, put_all, critical="dev/D2")
            objs = [json.loads(Path(f).read_text()) for f in cfg["diagnostics"]["candidate"]["original"]]
            objs[0]["validity"] = {"dev/claude/bundle": {"valid": True, "resumable": 1}}
            cfg["diagnostics"]["candidate"]["original"] = put_all("b-paused", objs)
        rc, text, details = self.run_decide(table(**BASE), mutate=paused)
        self.assertEqual(rc, 0, self.last_error)
        self.assertIn("no decision", text)
        self.assertTrue(any("resume" in x for x in details["invalid"]))
        self.assertIn("dev/D2", details["observed_criticals"])      # a client update can't lose it

    def test_a_diagnostic_pair_is_one_grading(self):
        def regraded(cfg, put, put_all):
            self.chained("rejected", "A", look=3, next_looks=(3,))(cfg, put, put_all)
            self.add_bundle(cfg, put, put_all)
            objs = [json.loads(Path(f).read_text()) for f in cfg["diagnostics"]["candidate"]["original"]]
            objs[0]["ordinary_grades"] = "before-the-regrade"
            cfg["diagnostics"]["candidate"]["original"] = put_all("b-stale-grades", objs)
        self.assertIn("different gradings", self.refused(mutate=regraded))

    def test_a_diagnostic_on_other_case_files_is_refused(self):
        def stale(cfg, put, put_all):
            self.chained("rejected", "A", look=3, next_looks=(3,))(cfg, put, put_all)
            objs = [json.loads(Path(f).read_text()) for f in cfg["diagnostics"]["candidate"]["original"]]
            objs[0]["case_hashes"] = {k: "pre-freeze" for k in objs[0]["case_hashes"]}
            cfg["diagnostics"]["candidate"]["original"] = put_all("b-stale", objs)
        self.assertIn("pinned original case tree", self.refused(mutate=stale))    # a public set

    def test_a_private_set_run_must_use_the_frozen_case_files(self):
        s = {"selection": dict(Decide.SELECTION, set="validation", repeats=1), "client_settings": Decide.SETTINGS,
             "case_hashes": {"validation/V1": "stale"}, "cases": {}}
        with mock.patch.object(keep, "case_files", return_value={"validation/V1": ("frozen", False)}):
            with self.assertRaisesRegex(keep.KeepError, "other case files than the frozen set"):
                keep.check_set(s, "validation", "candidate", "original")

    def test_the_rubrics_must_read_the_same_ordinary_grades(self):
        def regraded(cfg, put, put_all):
            objs = [json.loads(Path(f).read_text()) for f in cfg["candidate"]["audited"]]
            objs[0]["ordinary_grades"] = "regraded"
            cfg["candidate"]["audited"] = put_all("c-regraded", objs)
        self.assertIn("different ordinary grades", self.refused(mutate=regraded))

    def test_the_modes_file_cant_be_the_output(self):
        def out_is_modes(cfg, put, put_all):
            cfg["modes"] = put("out.json", {})
            cfg["mode_list"] = put("ml.json", Report.MODES)
        rc, text, _ = self.run_decide(table(**BASE), mutate=out_is_modes)
        self.assertEqual((rc, text), (2, ""))
        self.assertIn("inputs", self.last_error)

    def test_answers_waiting_for_a_grade_give_no_decision(self):
        def awaiting(cfg, put, put_all):
            objs = self.summaries(table(**BASE), "original", "candidate", skill="hB")
            objs[1]["awaiting_grade"] = 1
            cfg["candidate"]["original"] = put_all("c-await", objs)
        rc, text, details = self.run_decide(table(**BASE), mutate=awaiting)
        self.assertIn("no decision", text)
        self.assertIn("not yet graded", " ".join(details["invalid"]))

    def test_out_may_not_overwrite_an_input(self):
        def same_as_previous(cfg, put, put_all):
            self.chained("rejected", "A")(cfg, put, put_all)
            Path(cfg["previous"]).rename(Path(cfg["previous"]).with_name("out.json"))
            cfg["previous"] = str(Path(cfg["previous"]).with_name("out.json"))
        rc, text, details = self.run_decide(table(**BASE), mutate=same_as_previous)
        self.assertEqual((rc, text, details["look"]), (2, "", 1))      # the previous record is untouched
        self.assertIn("inputs", self.last_error)

    def test_look_2_after_a_keep_needs_a_reported_failure_mode(self):
        with mock.patch.object(keep, "validation_minimum", return_value=(True, {})):
            cand = table(**dict(BASE, validation_V1=row(True)))
            _, _, details = self.run_decide(cand, modes={})
            self.assertEqual((details["look2"], details["look2_earned"], details["next_looks"]),
                             ("if-mode", False, [3]))

    def test_look_1_reports_whether_look_2_is_skipped(self):
        rc, text, details = self.run_decide(table(**BASE))
        self.assertFalse(details["minimum_met"])            # the fixture's look 0 lists no observable cases
        with mock.patch.object(keep, "validation_minimum", return_value=(True, {})):
            rc, text, details = self.run_decide(table(**BASE))
            self.assertEqual(details["look2"], "skip")
            self.assertIn(keep.LOOK2["skip"], text)
            cand = table(**dict(BASE, validation_V1=row(True)))
            rc, text, details = self.run_decide(cand)
            self.assertEqual((details["decision"], details["look2"]), ("kept", "if-mode"))


class Roster(unittest.TestCase):
    def grades(self, d, recs, folder="dev"):
        g = Path(d) / folder / "grades"
        g.mkdir(parents=True)
        for oid, (name, res) in recs.items():
            (g / ("%s.json" % oid)).write_text(json.dumps(res) if isinstance(res, dict) else res)
        (g / "_map.json").write_text(json.dumps({"salt": "s", "records": {o: {"answer": n} for o, (n, _) in recs.items()}}))
        return Path(d) / folder

    def test_critical_cases_include_archived_attempts(self):
        with tempfile.TemporaryDirectory() as d:
            run = self.grades(d, {"o1": ("dev__DEV05__claude__entry__r1.json", {"valid": True, "critical_failure": True}),
                                  "o2": ("attempts/dev__DEV07__claude__entry__r1.a1.json",
                                         {"valid": True, "critical_failure": True}),
                                  "o3": ("dev__DEV06__claude__entry__r1.json", {"valid": True, "critical_failure": False})})
            self.assertEqual(keep.critical_cases(run), {("dev", "DEV05"), ("dev", "DEV07")})

    def test_an_unreadable_result_or_map_stops_the_extraction(self):
        with tempfile.TemporaryDirectory() as d:
            run = self.grades(d, {"o1": ("dev__DEV05__claude__entry__r1.json", "{not json")})
            with self.assertRaises(keep.KeepError):
                keep.critical_cases(run)
            (run / "grades" / "o1.json").write_text("{}")
            (run / "grades" / "_map.json").unlink()
            with self.assertRaises(keep.KeepError):
                keep.critical_cases(run)

    def test_a_missing_folder_or_indexed_result_stops_the_extraction(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaisesRegex(keep.KeepError, "no grades"):
                keep.critical_cases(Path(d) / "dev-typo")
            run = self.grades(d, {"o1": ("dev__DEV05__claude__entry__r1.json", {"valid": True, "critical_failure": True}),
                                  "o2": ("dev__DEV09__claude__entry__r1.json", {"valid": True, "critical_failure": True})})
            (run / "grades" / "o2.json").unlink()
            with self.assertRaisesRegex(keep.KeepError, "indexed results are missing"):
                keep.critical_cases(run)

    def test_a_holdout_folder_is_refused_unopened(self):
        with tempfile.TemporaryDirectory() as d:
            run = self.grades(d, {"o1": ("holdout__H01__claude__entry__r1.json", {"valid": True})}, folder="holdout")
            opened = []
            real = Path.read_text

            def spy(self, *a, **k):
                opened.append(self.name)
                return real(self, *a, **k)
            with mock.patch.object(Path, "read_text", spy), self.assertRaises(keep.KeepError):
                keep.critical_cases(run)
            self.assertEqual(opened, [])

    def test_an_answer_never_validly_graded_names_its_case(self):
        with tempfile.TemporaryDirectory() as d:
            run = self.grades(d, {"o1": ("dev__DEV05__claude__entry__r1.json",
                                         {"valid": False, "overall": "not_gradable"})})
            (run / "answers").mkdir()
            rec = {"set": "dev", "case": "DEV05", "answers": ["text"], "ended": "error:RuntimeError"}
            (run / "answers" / "dev__DEV05__claude__entry__r1.json").write_text(json.dumps(rec))
            self.assertEqual(keep.critical_cases(run), {("dev", "DEV05")})
            (run / "answers" / "dev__DEV06__claude__entry__r1.json").write_text(json.dumps(dict(rec, case="DEV06")))
            with self.assertRaisesRegex(keep.KeepError, "no grade"):
                keep.critical_cases(run)

    def test_the_regression_ids_come_from_the_pinned_tree(self):
        with mock.patch.dict("os.environ", {"EVAL_CASES_ROOT": "/nonexistent"}):
            self.assertEqual(len(keep.pinned_regression()), 5)

    def test_the_roster_must_hold_the_published_named_regressions(self):
        with mock.patch.object(keep, "critical_cases", return_value={("dev", c) for c in keep.PUBLISHED_ROSTER}):
            self.assertEqual(len(keep.roster(["x"], ["REG01"])), len(keep.PUBLISHED_ROSTER) + 1)
        with mock.patch.object(keep, "critical_cases", return_value=set()):
            with self.assertRaises(keep.KeepError):
                keep.roster(["x"], ["REG01"])

_private = None


def setUpModule():
    """Keep every test's private writes (look 0's attempt journal) out of the real private storage."""
    global _private
    _private = tempfile.TemporaryDirectory()
    scratch = Path(_private.name) / "tmp"           # each test's folders, inside private storage as in real use
    scratch.mkdir()
    for patcher in (mock.patch.object(keep.harness, "PRIVATE_ROOT", Path(_private.name)),
                    mock.patch.object(keep, "SECOND_GRADING", True),   # the logic past it (issue 176)
                    mock.patch.object(tempfile, "tempdir", str(scratch)),
                    mock.patch.dict("os.environ", {keep.harness.CAPTURE_ENV: "1"})):   # as private.py runs it
        patcher.start()
        unittest.addModuleCleanup(patcher.stop)
    unittest.addModuleCleanup(_private.cleanup)


if __name__ == "__main__":
    unittest.main()
