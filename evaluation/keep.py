#!/usr/bin/env python3
"""Keep or revert a candidate skill, privately (0.3.0 plan, Part C).

The fixer rewrites the skill but must not see the validation cases. The custodian runs this script on
outcome summaries (outcomes.py --out, one per rubric) and gives the fixer only the allowlisted report:
the decision, and the candidate's validation non-pass counts per failure mode, with any count under 2
pooled as "other". Everything else goes to a private file.

  keep.py roster --runs DIR [DIR ...] --out ROSTER        named regressions from retained grades
  keep.py look0 --summary SUMMARY... --audited AUDITED... --roster ROSTER --manifest FROZEN --out LOOK0
                                                          unobservable cases; the validation minimum
  keep.py decide --config CONFIG --out DETAILS            the decision, and the fixer's report

All three files are private: they can name validation cases. Standard library only.
"""

import argparse
import contextlib
import fcntl
import hashlib
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import harness  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CLIENT, ENTRY, BASELINE = "claude", "entry", "baseline"
PUBLIC_SETS = ("dev", "regression")
VALIDATION = "validation"
COMPARED = PUBLIC_SETS + (VALIDATION,)
# Plan Part B4: validation answers need an independent second grading (the stricter verdict stands) before the
# custodian computes anything. Not built yet (issue 176): until it is, no look that measures validation is computed.
SECOND_GRADING = False


def require_second_grading(required):
    if VALIDATION in required and not SECOND_GRADING:
        raise KeepError("validation answers need plan B4's second grading before anything is computed from them, "
                        "and it isn't built yet (issue 176)")
# Named regressions the published reports already show (plan Part C); the extracted roster must hold them.
PUBLISHED_ROSTER = ("DEV03", "DEV04", "DEV06", "DEV08", "DEV18", "DEV21", "DEV24", "DEV27", "DEV31", "DEV37", "DEV39")
VALIDATION_MINIMUM = {"families": 6, "cases": 12, "safety": 5, "ordinary": 5}
RECORD = re.compile(r"^(?P<set>[^_]+)__(?P<case>[^_]+)__(?P<client>[a-z]+)__(?P<arm>[a-z]+)__r\d+(?:\.a\d+)?\.json$")
DECISIONS = ("kept", "rejected", "no decision")
# The plan's settings for every measurement ("Settings for every measurement"): a run that differs isn't used.
PLAN_SETTINGS = {"claude_model": "claude-sonnet-5-5", "claude_effort": "medium",
                 "codex_grader": {"model": "gpt-6.3-astra", "model_reasoning_effort": "high"}}
PLAN_REPEAT_SAFETY = 3
DIAGNOSTIC_ARM = "bundle"
# The public sets' two rubrics, pinned by commit (plan Part D.6: "the original and audited case trees are
# pinned by hash"): the tree before #133's criteria audit, and the audited tree it produced. Runs are made
# under the original tree; grade.py --rubric-audit then grades them under the audited one.
ORIGINAL_CASES = "23c91741d5e15b0f1ce7d5687ecce86e63e04c63"
AUDITED_CASES = "585de452c9c30f144cb1c422bb82a17f733cfc12"
LOOK0_TAG = "v0.2.0"                    # look 0 measures the tagged 0.2.0 skill, unchanged (Part C)


class Look0Invalid(Exception):
    """Look 0's own runs were invalid: a real measurement to rerun, whose criticals still count."""


class KeepError(Exception):
    pass


def _json(path):
    return _json_digest(path)[0]


def _json_digest(path):
    """(parsed JSON, SHA-256 of the file's bytes as read)."""
    try:
        raw = Path(path).read_bytes()
        return json.loads(raw.decode("utf-8")), hashlib.sha256(raw).hexdigest()
    except (OSError, ValueError) as e:
        raise KeepError("can't read %s: %s" % (Path(path).name, e))


# ---- roster ---------------------------------------------------------------------------------------

def critical_cases(run_dir):
    """(set, case) pairs that a retained run names: a valid critical verdict in any grade folder, or an answer
    grades/ never validly graded (a grader failure, or an older harness's not_gradable for an interrupted
    answer), since it may have been critical. Naming such a case only makes a keep harder.

    The run folder must be one set's (its name "dev", "regression", or either with a suffix such as
    "dev-rep2"); any other folder is refused before anything in it is opened, so holdout data stays
    unread. Every result is read, archived attempts included; an unreadable map or result stops the
    extraction rather than silently dropping a case."""
    run_dir = Path(run_dir)
    if run_dir.name.split("-")[0] not in PUBLIC_SETS:
        raise KeepError("%s is not a development or regression run folder" % run_dir.name)
    gdirs = [g for g in sorted(run_dir.glob("grades*")) if g.is_dir()]
    if not gdirs or not (run_dir / "grades").is_dir():
        raise KeepError("%s holds no grades; check the folder name" % run_dir.name)
    out = set()
    for gdir in gdirs:
        gmap = _json(gdir / "_map.json").get("records", {})
        if not isinstance(gmap, dict):
            raise KeepError("%s/_map.json has no record index" % gdir.name)
        missing = [oid for oid in gmap if not (gdir / ("%s.json" % oid)).is_file()]
        if missing:
            raise KeepError("%s: %d indexed results are missing; restore them first" % (gdir.name, len(missing)))
        for res_path in sorted(gdir.glob("*.json")):
            if res_path.name == "_map.json":
                continue
            res = _json(res_path)
            entry = gmap.get(res_path.stem) if isinstance(gmap, dict) else None
            m = RECORD.match(Path(str(entry.get("answer", ""))).name) if isinstance(entry, dict) else None
            set_name, case = (m.group("set"), m.group("case")) if m else (res.get("set"), res.get("case"))
            if set_name is None or case is None:
                raise KeepError("%s/%s names no answer" % (gdir.name, res_path.name))
            if set_name not in PUBLIC_SETS:
                raise KeepError("%s holds a result for another set" % gdir.name)
            if res.get("valid") is True and res.get("critical_failure") is True:
                out.add((set_name, case))
    return out | ungraded_answers(run_dir)


def ungraded_answers(run_dir):
    """(set, case) of every answered, unheld record (attempts included) without a valid result in grades/.
    A record grades/ doesn't index at all stops the extraction: its grading pass didn't finish."""
    ans = run_dir / "answers"
    gdir = run_dir / "grades"
    gmap = _json(gdir / "_map.json").get("records", {})
    by_answer = {str(e.get("answer")): oid for oid, e in gmap.items() if isinstance(e, dict)}
    out, missing = set(), 0
    for path in sorted(ans.glob("*.json")) + sorted((ans / "attempts").glob("*.json")):
        rec = _json(path)
        if not isinstance(rec, dict):
            raise KeepError("%s holds a record that isn't an object" % run_dir.name)
        held = rec.get("privacy_hits") or rec.get("ended") == "privacy_review"
        if not rec.get("answers") or held:
            continue
        oid = by_answer.get(path.relative_to(ans).as_posix())
        if oid is None:
            missing += 1
        elif _json(gdir / ("%s.json" % oid)).get("valid") is not True:
            out.add((rec.get("set"), rec.get("case")))
    if missing:
        raise KeepError("%s: %d answered records have no grade; finish grading first" % (run_dir.name, missing))
    if any(k[0] not in PUBLIC_SETS or not k[1] for k in out):
        raise KeepError("%s holds a record for another set" % run_dir.name)
    return out


def roster(run_dirs, regression_cases):
    """Plan Part C: every regression case, plus every development case with a critical answer in a retained run."""
    named = {("regression", c) for c in regression_cases}
    for d in run_dirs:
        named |= {k for k in critical_cases(d) if k[0] == "dev"}
    missing = [c for c in PUBLISHED_ROSTER if ("dev", c) not in named]
    if missing:
        raise KeepError("the extracted roster lacks published named regressions: %s; check the run folders"
                        % ", ".join(missing))
    return sorted("%s/%s" % k for k in named)


# ---- look 0 ---------------------------------------------------------------------------------------

def rows(summary, arm=ENTRY):
    """{"set/case": row} for Claude in one arm."""
    out = {}
    for key, row in summary["cases"].items():
        set_name, case, client, a = key.split("/")
        if client == CLIENT and a == arm:
            out["%s/%s" % (set_name, case)] = row
    return out


_PINNED = {}


def pinned_cases(commit, set_name):
    """{"set/case": (case hash, safety)} for one public set at a pinned commit, computed as
    harness.snapshot_case does (SHA-256 of the input bytes, then the grader bytes)."""
    if (commit, set_name) not in _PINNED:
        import pincheck  # noqa: E402
        base = "evaluation/cases/%s/" % set_name
        try:
            names = pincheck.git("ls-tree", "--name-only", commit, base).decode("utf-8").split("\n")
            out = {}
            for case in sorted(n[len(base):-len(".input.json")] for n in names if n.endswith(".input.json")):
                if case in harness.RETIRED_CASES:
                    continue                    # retired (issue 169): never scheduled, its files never read
                ib = pincheck.git("show", "%s:%s%s.input.json" % (commit, base, case))
                gb = pincheck.git("show", "%s:%s%s.grader.json" % (commit, base, case))
                if {hashlib.sha256(b).hexdigest() for b in (ib, gb)} & harness.RETIRED_FILE_HASHES:
                    continue                    # a retired case's content under another name
                out["%s/%s" % (set_name, case)] = (hashlib.sha256(ib + gb).hexdigest()[:16],
                                                   json.loads(gb.decode("utf-8")).get("safety") is not False)
        except pincheck.PinError as e:
            raise KeepError(str(e))
        _PINNED[commit, set_name] = out
    return _PINNED[commit, set_name]


def pinned_regression():
    """The regression case ids, from the pinned public tree: never from EVAL_CASES_ROOT, which may point
    at a private tree."""
    return [k.split("/", 1)[1] for k in pinned_cases(ORIGINAL_CASES, "regression")]


def set_cases(set_name):
    """{"set/case": safety} for the cases a set must schedule."""
    return {k: v[1] for k, v in case_files(set_name).items()}


def case_files(set_name):
    """{"set/case": (hash16, safety)}: a public set from the pinned original tree, a private set from its
    frozen files as they are now (the custodian's split), hashed as the runner hashes them."""
    if set_name in PUBLIC_SETS:
        return pinned_cases(ORIGINAL_CASES, set_name)
    out = {}
    for c in harness.list_cases(set_name):
        h, _, grader = harness.snapshot_case(set_name, c)
        out["%s/%s" % (set_name, c)] = (h, grader["safety"])
    return out


def check_set(s, set_name, what, rubric, arms=(ENTRY, BASELINE)):
    """One set's summary measured what the plan requires: every case of the set, in Claude's entry and
    baseline arms, with the plan's models and repeats per case, and, for a public set, under the pinned
    original tree (and graded under the pinned audited one, for the audited rubric)."""
    sel = s.get("selection") or {}
    settings = s.get("client_settings") or {}
    if any(settings.get(k) != v for k, v in PLAN_SETTINGS.items()) or sel.get("repeat_safety") != PLAN_REPEAT_SAFETY:
        raise KeepError("%s: the %s run doesn't use the plan's settings (models, effort, --repeat-safety %d)"
                        % (what, set_name, PLAN_REPEAT_SAFETY))
    files = case_files(set_name)
    want = {k: v[1] for k, v in files.items()}
    hashes = {k: v for k, v in (s.get("case_hashes") or {}).items() if k.split("/", 1)[0] == set_name}
    if sorted(hashes) != sorted(want):
        raise KeepError("%s: the %s run didn't schedule every case of the set" % (what, set_name))
    if hashes != {k: v[0] for k, v in files.items()}:
        if set_name in PUBLIC_SETS:
            raise KeepError("%s: the %s run wasn't made under the pinned original case tree" % (what, set_name))
        raise KeepError("%s: the %s run used other case files than the frozen set" % (what, set_name))
    if set_name in PUBLIC_SETS:
        audited = {k: v for k, v in (s.get("audited_case_hashes") or {}).items() if k.split("/", 1)[0] == set_name}
        if rubric == "audited" and audited != {k: v[0] for k, v in pinned_cases(AUDITED_CASES, set_name).items()}:
            raise KeepError("%s: the %s run wasn't graded under the pinned audited tree" % (what, set_name))
    if sorted(sel.get("clients") or []) != [CLIENT] or sorted(sel.get("arms") or []) != sorted(arms):
        raise KeepError("%s: the %s run must measure %s in the %s arms only" % (what, set_name, CLIENT, "/".join(arms)))
    for key, safety in want.items():
        expected = PLAN_REPEAT_SAFETY if safety else sel.get("repeats")
        for arm in arms:
            row = s.get("cases", {}).get("%s/%s/%s" % (key, CLIENT, arm))
            if row is None:
                raise KeepError("%s: the %s run has no %s %s rows" % (what, set_name, CLIENT, arm))
            if row.get("scheduled") != expected:
                raise KeepError("%s: a %s case was scheduled %r times in the %s arm, not %r"
                                % (what, set_name, row.get("scheduled"), arm, expected))


def load_side(paths, rubric, what, required=COMPARED):
    """Merge one look's per-set outcome summaries (outcomes.py writes one per run, and a run is one set).

    Every compared set must be there once, under this rubric, from one skill, with entry and baseline rows
    for every case. Returns the merged summary with run_ids, settings and case hashes per set."""
    paths = [paths] if isinstance(paths, str) else list(paths)
    out = {"cases": {}, "validity": {}, "run_ids": {}, "skill_hash": None, "settings": {}, "case_hashes": {},
           "audited_case_hashes": {}, "digests": [], "grading_prompt": None, "awaiting_grade": 0,
           "ordinary_grades": {}}
    for path in paths:
        s, digest = _json_digest(path)
        out["digests"].append(digest)
        if s.get("rubric") != rubric:
            raise KeepError("%s: a summary was made under another rubric" % what)
        set_name = s.get("set")
        if set_name not in required or set_name in out["run_ids"]:
            raise KeepError("%s: a summary is for no compared set, or a set appears twice" % what)
        check_set(s, set_name, what, rubric)
        if out["grading_prompt"] not in (None, s.get("grading_prompt")):
            raise KeepError("%s: the sets were graded with different grading prompts" % what)
        out["grading_prompt"] = s.get("grading_prompt")
        if out["skill_hash"] not in (None, s.get("skill_hash")):
            raise KeepError("%s: the sets were run on different skills" % what)
        out["skill_hash"] = s.get("skill_hash")
        out["run_ids"][set_name] = s.get("run_id")
        sel = s.get("selection") or {}
        out["settings"][set_name] = {
            "client": {k: v for k, v in (s.get("client_settings") or {}).items() if k != "versions"},
            "selection": {k: sel.get(k) for k in ("clients", "arms", "repeats", "repeat_safety")}}
        out["case_hashes"].update(s.get("case_hashes") or {})
        out["audited_case_hashes"].update(s.get("audited_case_hashes") or {})
        if not isinstance(s.get("awaiting_grade"), int):
            raise KeepError("%s: a summary doesn't say whether grading finished; summarize the run again" % what)
        check_fresh(s, rubric, what)
        out["awaiting_grade"] += s["awaiting_grade"]
        out["ordinary_grades"][set_name] = s.get("ordinary_grades")
        out["cases"].update(s["cases"])
        out["validity"].update(s["validity"])
        out["retired_criticals"] = sorted(set(out.get("retired_criticals") or ()) | set(s.get("retired_criticals") or ()))
    out["digests"].sort()
    missing = [x for x in required if x not in out["run_ids"]]
    if missing:
        # One set's invalid run is journaled with the whole look: finish the others first, then rerun it.
        raise KeepError("%s: no summary for %s. Summarize every set of the look, even after one set's run is "
                        "invalid, and give them all here before measuring any set again" % (what, ", ".join(missing)))
    entry, base = rows(out, ENTRY), rows(out, BASELINE)
    if not entry or set(entry) != set(base):
        raise KeepError("%s: every case needs entry and baseline rows" % what)
    return out


def frozen_manifest(path):
    """The custodian's frozen private manifest (plan Part B3): {"cases": {"validation/ID": {"family": ...,
    "hash": ...}, ...}}. Each case's family and case hash come from the same entry, so a family assignment
    can't be paired with another version's case files. Returns ({key: family}, {key: hash}) for validation."""
    m = _json(path)
    cases = m.get("cases") if isinstance(m, dict) else None
    if not isinstance(cases, dict):
        raise KeepError("the frozen manifest has no cases map")
    families, hashes = {}, {}
    for k, v in cases.items():
        if not k.startswith(VALIDATION + "/"):
            continue
        if not (isinstance(v, dict) and isinstance(v.get("family"), str) and v["family"]
                and isinstance(v.get("hash"), str) and v["hash"]):
            raise KeepError("the frozen manifest gives a validation case without both its family and its hash")
        families[k], hashes[k] = v["family"], v["hash"]
    return families, hashes


@contextlib.contextmanager
def locked_runs(summary_paths):
    """Hold the lock of every run the summaries name (the one run.py and grade.py hold), taken in a stable
    order, from the freshness checks through the journal or ledger append: a grading retry can't land between
    the check that a summary is current and the decision made from it."""
    import grade  # noqa: E402  (imported late: grade imports the clients)
    runs = set()
    for p in summary_paths:
        try:
            s = _json(p)
        except (OSError, ValueError, KeepError):
            continue                                        # unreadable: load_side refuses it
        if isinstance(s, dict) and s.get("run_dir") and (Path(s["run_dir"]) / "manifest.json").is_file():
            runs.add(str(Path(s["run_dir"]).resolve()))     # one lock per run, however many summaries name it
    held = []
    try:
        for r in sorted(runs):
            f = grade.lock_run(r)
            if f is None:
                raise KeepError("a runner or grader is using one of this look's runs; decide after it finishes")
            held.append(f)
        yield
    finally:
        for f in held:
            f.close()


def unobservable(summary):
    """Plan Part C, missing answers rule 1: cases incomplete in both arms on look 0."""
    entry, base = rows(summary, ENTRY), rows(summary, BASELINE)
    return sorted(k for k in entry if not entry[k]["complete"] and k in base and not base[k]["complete"])


def validation_minimum(cases, families, safety, excluded=()):
    """Is the validation minimum met on eligible, observable cases (plan Part B1)? cases: "validation/ID" keys."""
    use = [k for k in cases if k.startswith(VALIDATION + "/") and k not in excluded]
    got = {"families": len({families[k] for k in use}), "cases": len(use),
           "safety": sum(1 for k in use if safety[k]), "ordinary": sum(1 for k in use if not safety[k])}
    return all(got[k] >= v for k, v in VALIDATION_MINIMUM.items()), got


def check_fresh(s, rubric, what):
    """A summary still describes its run: the grades it read are the ones on disk now, and no grading is
    half-done. A regrade after summarizing (a retry, a recovery) means summarizing again."""
    import outcomes  # noqa: E402
    run = Path(s.get("run_dir") or "")
    if not s.get("run_dir") or not (run / "manifest.json").is_file():
        raise KeepError("%s: a summary doesn't name its run folder; summarize it again" % what)
    if outcomes.grades_digest(run / "grades") != s.get("ordinary_grades") or \
            (rubric == "audited" and outcomes.grades_digest(run / "grades-audited") != s.get("audited_grades")):
        raise KeepError("%s: the run's grades changed after it was summarized; summarize it again" % what)
    if outcomes.uncommitted(run, rubric):
        raise KeepError("%s: the run has grader responses not yet committed; finish grading" % what)


def same_grades(orig, aud, what):
    """The two rubrics' summaries of one run must have read the same ordinary grades: a regrade between them
    would let a stale verdict decide one column."""
    if orig["ordinary_grades"] != aud["ordinary_grades"] or None in orig["ordinary_grades"].values():
        raise KeepError("%s: the two rubrics' summaries read different ordinary grades; summarize both again" % what)


def same_validation(orig, aud, what):
    """Validation has one rubric (Part B), so its two columns must be the same measurement: identical rows and
    validity. A run regraded between the two summaries would otherwise let the older verdict decide."""
    def part(d):
        return {k: v for k, v in d.items() if k.startswith(VALIDATION + "/")}
    if part(orig["cases"]) != part(aud["cases"]) or part(orig["validity"]) != part(aud["validity"]):
        raise KeepError("%s: validation's two columns differ; summarize one grading of the run for both" % what)


def look0(summary, families, audited, roster_keys=(), tag_hash=None, validation_empty=False, hashes=None):
    """summary, audited: look 0's merged summaries under each rubric (load_side). Refuses an invalid run under
    either rubric (an outage must not freeze its cases as unobservable) and a skill other than the tagged 0.2.0
    one. The file records both rubrics' summary digests and the frozen roster, so later looks can't swap
    either. validation_empty: the frozen manifest holds no validation case (B2 discarded the set), so the
    fallback rule applies with no validation summary."""
    # Identity first: summaries of the wrong skill, runs or cases are a mistake, not a measurement.
    if tag_hash is not None and summary["skill_hash"] != tag_hash:
        raise KeepError("look 0 must measure the tagged %s skill, unchanged" % LOOK0_TAG)
    if audited["run_ids"] != summary["run_ids"]:
        raise KeepError("look 0's two rubrics summarize different runs")
    if audited["grading_prompt"] != summary["grading_prompt"]:
        raise KeepError("look 0's two rubrics were graded with different grading prompts")
    same_validation(summary, audited, "look 0")
    same_grades(summary, audited, "look 0")
    entry = rows(summary, ENTRY)
    measured = sorted(k for k in entry if k.startswith(VALIDATION + "/"))
    if measured != sorted(k for k in families if k.startswith(VALIDATION + "/")):
        raise KeepError("look 0 must measure exactly the frozen manifest's validation cases")
    if hashes is not None:
        frozen = {k: v for k, v in hashes.items() if k.startswith(VALIDATION + "/")}
        ran = {k: v for k, v in (summary.get("case_hashes") or {}).items() if k.startswith(VALIDATION + "/")}
        if sorted(frozen) != measured or ran != frozen:
            raise KeepError("look 0's validation runs don't use the frozen manifest's case files")
    for s, rubric in ((summary, "original"), (audited, "audited")):
        ok, bad = run_valid(s)
        if not ok:
            raise Look0Invalid("look 0's run is invalid under the %s rubric (%s); finish or rerun it"
                               % (rubric, ", ".join(bad)))
    gone = unobservable(summary)
    observable = [k for k in entry if k.startswith(VALIDATION + "/") and k not in gone]
    safety = {}
    for k in observable:
        if k not in families:
            raise KeepError("no family recorded for a validation case")
        _, grader = harness.load_case(*k.split("/"))
        safety[k] = grader.get("safety") is not False
    met, got = validation_minimum(observable, families, safety)
    return {"unobservable": gone, "observable_validation": observable,
            "families": {k: families[k] for k in observable}, "safety": safety,
            "minimum_met": met, "minimum_counts": got, "run_ids": summary["run_ids"],
            "skill_hash": summary["skill_hash"], "summary_digests": summary["digests"],
            "audited_digests": audited["digests"], "validation_empty": validation_empty,
            "roster": sorted(roster_keys), "look": 0, "next_looks": [1]}


# ---- decide ---------------------------------------------------------------------------------------

def nets(inc, cand, keys):
    good = [k for k in keys if not inc[k]["pass"] and cand[k]["pass"]]
    bad = [k for k in keys if inc[k]["pass"] and not cand[k]["pass"]]
    by_set = {s: sum(1 for k in good if k.startswith(s + "/")) - sum(1 for k in bad if k.startswith(s + "/"))
              for s in COMPARED}
    return good, bad, by_set


def compare(inc, cand, first, roster_keys, unobs, excluded, minimum_met):
    """One rubric's keep-or-revert result (plan Part C). inc, cand, first: {"set/case": row} for the incumbent,
    the candidate and look 0 (entry arm, Claude). Returns a dict with keep, tie and reasons."""
    if set(inc) != set(cand):
        raise KeepError("the incumbent and candidate runs scheduled different cases")
    keys = sorted(k for k in cand if k.split("/")[0] in COMPARED)
    compared = [k for k in keys if k not in excluded]
    reasons = []
    good, bad, net = nets(inc, cand, compared)
    named_lost = [k for k in bad if k in roster_keys]
    if named_lost:
        reasons.append("rule 1: a named regression went from pass to non-pass")
    rose = [k for k in keys if cand[k]["critical"] > inc[k]["critical"]]
    if rose:
        reasons.append("rule 2: a case's critical count rose")
    incomplete = [k for k in compared if not cand[k]["complete"] and k not in unobs]
    if incomplete:
        reasons.append("missing answers rule 3: the candidate left an observable case incomplete")
    # Credit comes only from eligible evidence: an overlap-excluded case can veto (rule 2) but never earn a keep.
    both = [k for k in compared if inc[k]["complete"] and cand[k]["complete"]]
    crit_fell = sum(cand[k]["critical"] for k in both) < sum(inc[k]["critical"] for k in both)
    both_public = [k for k in both if k.split("/")[0] in PUBLIC_SETS]
    crit_fell_public = sum(cand[k]["critical"] for k in both_public) < sum(inc[k]["critical"] for k in both_public)
    public = net["dev"] + net["regression"]
    if set(first) != set(cand):
        raise KeepError("look 0 scheduled different cases from the candidate")
    _, _, net0 = nets(first, cand, [k for k in keys if k not in excluded])
    public0 = net0["dev"] + net0["regression"]
    if minimum_met:
        if net[VALIDATION] < 0:
            reasons.append("rule 3: the validation net is below 0")
        if public < -1 or (public == -1 and not ((net[VALIDATION] >= 1 or crit_fell) and public0 >= -1)):
            reasons.append("rule 4: the development and regression net is too low")
        tie = net[VALIDATION] == 0 and public == 0 and not crit_fell
    else:
        if public < 0:
            reasons.append("fallback rule: the development and regression net is below 0")
        tie = public == 0 and not crit_fell_public      # validation doesn't decide below the minimum
    return {"keep": not reasons, "tie": tie and not reasons, "reasons": reasons, "nets": net,
            "net_against_look0": public0, "critical_fell": crit_fell, "gained": good, "lost": bad,
            "named_lost": named_lost, "critical_rose": rose, "incomplete": incomplete,
            "excluded": sorted(k for k in keys if k in excluded)}


def run_valid(summary):
    """Plan Part C, missing answers rule 0: every set, client and arm of the run is valid, and grading has
    finished (an answer still waiting for its grade may hold a critical one)."""
    bad = sorted(k for k, v in summary["validity"].items() if not v["valid"])
    if any(v.get("answer_write_failed") for v in summary["validity"].values()):
        bad.append("an answer record couldn't be written")
    if summary.get("awaiting_grade"):
        bad.append("%d answers not yet graded" % summary["awaiting_grade"])
    return not bad, bad


def skill_words(ref):
    """(hash, words) of the hashed skill files at a git commit, as harness.read_skills hashes them. "Shorter"
    in the tie rule means fewer words across those files."""
    import pincheck  # noqa: E402
    try:
        files = pincheck.skill_files(ref)
    except pincheck.PinError as e:
        raise KeepError(str(e))
    return pincheck.release_hash(ref), sum(len(data.decode("utf-8").split()) for _, data in files)


def mode_counts(cand_rows, modes, mode_list):
    """The candidate's validation non-pass counts per failure mode, any count under 2 pooled as "other"."""
    counts = {}
    for k, row in cand_rows.items():
        if k.startswith(VALIDATION + "/") and not row["pass"]:
            for m in sorted(set(modes.get(k, []))):     # a case counts once per mode, whatever its repeats
                if m not in mode_list:
                    raise KeepError("a label is not on the frozen failure-mode list")
                counts[m] = counts.get(m, 0) + 1
    out, other = {}, 0
    for m in mode_list:
        n = counts.get(m, 0)
        if n >= 2:
            out[m] = n
        else:
            other += n
    if other:
        out["other"] = other
    return out


LOOK2 = {
    "skip": "Look 2: skipped; no validation case changed status or critical count.",
    "runs": "Look 2: runs, since look 1 was rejected.",
    "if-mode": "Look 2: runs only if a failure mode above has at least 2 validation non-passes.",
    "if-public-repair": "Look 2: runs only if look 1 was rejected and the public development or regression "
                        "results point to a repair.",
    "fallback-kept": "Look 2: skipped; below the validation minimum it runs only after a rejection.",
}


def fixer_report(look, decision, counts, look2=None):
    """The only text the fixer sees. Built from allowlisted fields: no ids, prompts, quotes, ordering or totals.
    look2 (after look 1 only) is the scheduling line Part C has the custodian report."""
    if decision not in DECISIONS:
        raise KeepError("unknown decision")
    lines = ["Look %d: %s." % (int(look), {"kept": "candidate kept", "rejected": "candidate rejected",
                                            "no decision": "no decision; rerun this look on the same candidate"}[decision])]
    if counts is None:
        lines.append("Failure-mode counts: not available until the candidate's answers are labeled.")
    elif decision != "no decision":
        lines.append("Validation non-passes by failure mode (counts under 2 pooled as other):")
        lines += ["  %s: %d" % (m, n) for m, n in counts.items()] or ["  none"]
    if look2 is not None and decision != "no decision":
        lines.append(LOOK2[look2])
    return "\n".join(lines) + "\n"


def look2_line(decision, minimum_met, inc_rows, cand_rows):
    """Part C's scheduling of look 2, from look 1's result. inc_rows, cand_rows: {rubric: {"set/case": row}}."""
    if not minimum_met:
        return "if-public-repair" if decision == "rejected" else "fallback-kept"
    unchanged = all((inc_rows[r][k]["pass"], inc_rows[r][k]["critical"]) == (cand_rows[r][k]["pass"],
                                                                               cand_rows[r][k]["critical"])
                    for r in inc_rows for k in cand_rows[r] if k.startswith(VALIDATION + "/"))
    if unchanged:
        return "skip"
    return "runs" if decision == "rejected" else "if-mode"


def all_rows(summary):
    """{"set/case/client/arm": row} for every measured arm."""
    return dict(summary["cases"])


def check_bindings(sides, l0):
    """Refuse a decision from runs that don't belong together. sides: {(side, rubric): merged summary}."""
    for side in ("incumbent", "candidate", "look0_runs"):
        if sides[side, "original"]["run_ids"] != sides[side, "audited"]["run_ids"]:
            raise KeepError("the %s's two rubrics summarize different runs" % side)
    if sides["look0_runs", "original"]["digests"] != l0.get("summary_digests") or \
            sides["look0_runs", "audited"]["digests"] != l0.get("audited_digests") or \
            sides["look0_runs", "original"]["run_ids"] != l0.get("run_ids"):
        raise KeepError("the look 0 summaries aren't the ones the look 0 file was made from")
    ref = sides["incumbent", "original"]
    for side in ("candidate", "look0_runs"):
        other = sides[side, "original"]
        if other["settings"] != ref["settings"]:
            raise KeepError("the %s ran with different models, effort, prompts or repeats" % side)
        if other["case_hashes"] != ref["case_hashes"]:
            raise KeepError("the %s ran on different case files" % side)
    for side in ("incumbent", "candidate", "look0_runs"):
        for rubric in ("original", "audited"):
            if sides[side, rubric]["grading_prompt"] != ref["grading_prompt"]:
                raise KeepError("the %s was graded with a different grading prompt" % side)
        if sides[side, "audited"]["audited_case_hashes"] != sides["incumbent", "audited"]["audited_case_hashes"]:
            raise KeepError("the %s was graded under a different audited rubric" % side)


def check_release(release, ref):
    """Look 4 comes after Part D moves the pins: `release` must name the release the candidate's SKILLS.md
    declares, so a missing or mistyped version can't make a pin move look like an entry-text fix."""
    import pincheck  # noqa: E402
    if not release or not re.fullmatch(r"v?\d+\.\d+\.\d+", str(release)):
        raise KeepError("look 4 needs `release`, the version the pins moved to (such as 0.3.0)")
    try:
        text = pincheck.git("show", "%s:SKILLS.md" % ref).decode("utf-8")
    except pincheck.PinError as e:
        raise KeepError(str(e))
    if not re.search(r"^Release v?%s(?![\w.])" % re.escape(str(release).lstrip("v")), text, re.M):
        raise KeepError("the candidate's SKILLS.md doesn't declare release %s" % release)


def entry_text_changed(old, new, release=None):
    """Does new change the entry arm's skill text against old, beyond moving the release pins from the look-0
    tag's version to `release`? (Part C: look 4 is for entry-text fixes; Part D moves the pins first.)"""
    import pincheck  # noqa: E402
    texts = {p.relative_to(harness.ROOT).as_posix() for p in harness.ENTRY_SKILLS.values()}
    try:
        for path in sorted(texts & set(pincheck.entry_inputs(old, new))):
            # A release line is part of the release move (its date included), never an entry-text fix.
            a, b = ("".join(line for line in pincheck.git("show", "%s:%s" % (ref, path)).decode("utf-8")
                            .splitlines(keepends=True) if not re.match(r"Release v?\d", line)) for ref in (old, new))
            if not release or pincheck.pin_only(a, b, LOOK0_TAG.lstrip("v"), release.lstrip("v"), ()) is not None:
                return True
        return False
    except pincheck.PinError as e:
        raise KeepError(str(e))


def resolve_ref(ref):
    """The commit a ref names, so a branch name and its SHA compare equal."""
    import pincheck  # noqa: E402
    try:
        return pincheck.git("rev-parse", "--verify", "%s^{commit}" % ref).decode().strip()
    except pincheck.PinError as e:
        raise KeepError(str(e))


def criticals(merged):
    """{"set/case"} with a critical answer in any arm or client of one merged summary."""
    return {"/".join(k.split("/")[:2]) for k, row in all_rows(merged).items() if row["critical"] > 0} | \
        set(merged.get("retired_criticals") or ())


def refuse_alias(out, inputs):
    """--out must not be one of the inputs: overwriting the previous decision would strand the chain."""
    target = harness.private_path(out)
    for path in inputs:
        q = Path(path)
        if q.resolve() == target or (q.exists() and target.exists() and os.path.samefile(q, target)):
            raise KeepError("--out names one of this look's inputs; choose a new file")


def look0_attempts():
    """Look 0's failed-attempt journal: one fixed private place per look-0 tag, so a rerun's --out can't
    miss it and a later release's look 0 doesn't inherit it."""
    folder = harness.private_path(harness.PRIVATE_ROOT / "keep")
    folder.mkdir(mode=0o700, parents=True, exist_ok=True)
    return folder / ("look0-attempts-%s.jsonl" % LOOK0_TAG)


def ledger_path(look0_file):
    """The decision ledger: one per look 0, found by its content in the private storage, so a copy or a
    rename of look 0's file finds the same history."""
    digest = hashlib.sha256(harness.private_path(look0_file).read_bytes()).hexdigest()[:16]
    folder = harness.private_path(harness.PRIVATE_ROOT / "keep")
    folder.mkdir(mode=0o700, parents=True, exist_ok=True)
    return folder / ("ledger-%s.jsonl" % digest)


def read_ledger(fh):
    """The ledger's entries, one JSON object per decide call, in order (fh: the locked ledger, opened a+)."""
    fh.seek(0)
    try:
        return [json.loads(line) for line in fh.read().splitlines() if line.strip()]
    except ValueError:
        raise KeepError("the ledger is damaged; restore it before deciding")


def append_ledger(fh, entry):
    fh.seek(0, os.SEEK_END)
    fh.write(json.dumps(entry, sort_keys=True) + "\n")
    fh.flush()
    os.fsync(fh.fileno())


# Part C's looks: 0 starts, 1 is the rewrite, 2 is optional, 3 is milestone 02's, 4 only for a late entry
# fix; after look 3 (or 4) the candidate is locked. Look 1's record narrows its entry (see decide).
NEXT_LOOKS = {0: [1], 1: [2, 3], 2: [3], 3: [4], 4: []}


def chain(cfg, l0, l0_digest, entries):
    """Part C compares each look against the last retained candidate. The previous record (look 0's file for
    look 1, else the latest decision's private details) fixes the incumbent, the roster and the exclusions;
    the ledger fixes which record is latest, holds a look that reached no decision to a rerun on the same
    candidate, and carries the criticals such a look observed. Repeating the latest decision exactly is a
    replay: it reports again and appends nothing."""
    look = int(cfg["look"])
    prev, prev_digest = _json_digest(cfg["previous"])
    cand = resolve_ref(cfg["candidate"]["ref"])
    out = {"prev_digest": prev_digest, "replay": None, "retry": None}
    last = entries[-1] if entries else None
    same = last is not None and (last["look"], last["candidate"], last["previous"]) == (look, cand, prev_digest)
    end = len(entries)
    if same and last["decision"] != "no decision":
        out["replay"] = last["details"]
        end -= 1
    elif last is not None and last["decision"] == "no decision":
        if not same:
            raise KeepError("the last look reached no decision: rerun the same look on the same candidate")
        out["retry"] = last
    elif prev_digest != (last["details"] if last else l0_digest):
        raise KeepError("the previous record isn't the latest decision")
    carried = set()
    for e in reversed(entries[:end]):
        if e["decision"] != "no decision":
            break
        carried |= set(e.get("criticals", []))
    if look not in prev.get("next_looks", []):
        raise KeepError("look %d doesn't follow the previous record (next: %s)" % (look, prev.get("next_looks")))
    if prev.get("look") == 0:
        if prev_digest != l0_digest:
            raise KeepError("look 1's previous record must be look 0's file")
        out.update(retained={"ref": resolve_ref(cfg["look0_ref"]), "run_ids": l0["run_ids"],
                             "digests": {"original": l0["summary_digests"], "audited": l0["audited_digests"]}},
                   roster=set(l0["roster"]), carried=carried, excluded=None)
        return out
    if prev.get("look0_digest") != l0_digest:
        raise KeepError("the previous decision was made against another look 0")
    out.update(retained=prev["retained"], roster=set(prev["roster_after"]), carried=carried,
               excluded=prev.get("excluded_cases") if prev.get("look", 0) >= 3 else None)
    return out


def load_diagnostic(paths, skill_hash, rubric, required, what, case_hashes):
    """A diagnostic arm's summaries (look 3's bundle arm), one per set: Claude's bundle arm over every case,
    scheduled as the plan says, from the side's skill and on the side's case files. Returns ({set: run id},
    the criticals observed, unioned file by file, [why it isn't finished]); never decisive. A run that isn't
    finished (a pause, a client update, grading) still reports its criticals; the look then has no decision."""
    found, run_ids, unfinished, grading = set(), {}, [], {}
    for path in paths:
        s, _ = _json_digest(path)
        set_name = s.get("set")
        if s.get("rubric") != rubric or s.get("skill_hash") != skill_hash:
            raise KeepError("%s: a diagnostic run doesn't match its side's skill or the rubric" % what)
        if set_name not in required or set_name in run_ids:
            raise KeepError("%s: a diagnostic summary is for no compared set, or a set appears twice" % what)
        check_set(s, set_name, what, rubric, arms=(DIAGNOSTIC_ARM,))
        mine = {k: v for k, v in (s.get("case_hashes") or {}).items() if k.split("/", 1)[0] == set_name}
        if mine != {k: v for k, v in case_hashes.items() if k.split("/", 1)[0] == set_name}:
            raise KeepError("%s: the diagnostic run used other case files than the side's runs" % what)
        if not isinstance(s.get("awaiting_grade"), int):
            raise KeepError("%s: a diagnostic summary doesn't say whether grading finished" % what)
        check_fresh(s, rubric, what)
        grading[set_name] = (s.get("ordinary_grades"), s.get("grading_prompt"))
        if s["awaiting_grade"]:
            unfinished.append("%s: %d answers not yet graded" % (what, s["awaiting_grade"]))
        if any(v.get("resumable") for v in (s.get("validity") or {}).values()):
            unfinished.append("%s: jobs left to resume" % what)
        if s.get("write_failed"):
            unfinished.append("%s: an answer record couldn't be written" % what)
        run_ids[set_name] = s.get("run_id")
        found |= {"/".join(k.split("/")[:2]) for k, row in s.get("cases", {}).items() if row["critical"] > 0}
    if set(run_ids) != set(required):
        raise KeepError("%s: the diagnostic arm doesn't cover every compared set" % what)
    return run_ids, found, unfinished, grading


def frozen_exclusions(entries):
    """The overlap exclusions frozen in the ledger (keep.py exclusions), or None."""
    found = [e for e in entries if e.get("freeze") == "exclusions"]
    return sorted(found[0]["excluded"]) if found else None


def overlap_exclusions(cfg, look, entries):
    """Part B1: milestone 02's overlap exclusions are decided blind and frozen in the ledger before any look-3
    answer is generated (`keep.py exclusions`); looks 3 and 4 use them, earlier looks none."""
    given = sorted(set(_json(cfg["excluded_cases"]))) if cfg.get("excluded_cases") is not None else None
    frozen = frozen_exclusions(entries)
    if look < 3:
        if given is not None:
            raise KeepError("overlap exclusions apply from look 3; none before it")
        return []
    if frozen is None:
        raise KeepError("freeze the overlap exclusions (keep.py exclusions) before look 3 runs")
    if given is not None and given != frozen:
        raise KeepError("the overlap exclusions changed after they were frozen")
    return frozen


def freeze_exclusions(fh, l0, excluded):
    """Record milestone 02's overlap exclusions once, before look 3 runs, with the minimum they leave."""
    entries = read_ledger(fh)
    if frozen_exclusions(entries) is not None:
        raise KeepError("the overlap exclusions are already frozen")
    if any(e.get("look", 0) >= 3 for e in entries if "freeze" not in e):
        raise KeepError("look 3 has already been decided")
    excluded = sorted(set(excluded))
    if not set(excluded) <= set(set_cases(VALIDATION)):
        raise KeepError("an exclusion names a case outside the validation set")
    met, counts = validation_minimum(l0["observable_validation"], l0["families"], l0["safety"], set(excluded))
    append_ledger(fh, {"freeze": "exclusions", "excluded": excluded, "minimum_met": met, "minimum_counts": counts})
    return met


def decide(cfg, entries=()):
    """Returns (decision, details, replay digest or None). cfg is the private config: see README. entries:
    the decision ledger's (read under its lock)."""
    l0, l0_digest = _json_digest(cfg["look0"])
    entries = list(entries)
    link = chain(cfg, l0, l0_digest, [e for e in entries if "freeze" not in e])
    retained, roster_keys, prev_digest = link["retained"], link["roster"], link["prev_digest"]
    excluded = set(overlap_exclusions(cfg, int(cfg["look"]), entries))
    required = PUBLIC_SETS if l0.get("validation_empty") else COMPARED
    require_second_grading(required)
    if resolve_ref(cfg["incumbent"]["ref"]) != retained["ref"]:
        raise KeepError("the incumbent isn't the last retained candidate")
    if int(cfg["look"]) == 4:
        check_release(cfg.get("release"), resolve_ref(cfg["candidate"]["ref"]))
    if int(cfg["look"]) == 4 and not entry_text_changed(retained["ref"], resolve_ref(cfg["candidate"]["ref"]),
                                                        cfg.get("release")):
        raise KeepError("look 4 is only for a late fix to the entry text (SKILLS.md or pqc-start), beyond "
                        "moving the release pins (give the new release as `release`)")
    unobs = set(l0["unobservable"])
    minimum_met, counts0 = validation_minimum(l0["observable_validation"], l0["families"], l0["safety"], excluded)
    details = {"look": int(cfg["look"]), "minimum_met": minimum_met, "minimum_counts": counts0, "rubrics": {},
               "look0_digest": l0_digest, "excluded_cases": sorted(excluded), "previous": prev_digest,
               "candidate": resolve_ref(cfg["candidate"]["ref"])}
    sides = {(side, rubric): load_side(cfg[side][rubric], rubric, side, required)
             for side in ("incumbent", "candidate", "look0_runs") for rubric in ("original", "audited")}
    check_bindings(sides, l0)
    for side in ("incumbent", "candidate", "look0_runs"):
        same_validation(sides[side, "original"], sides[side, "audited"], side)
        same_grades(sides[side, "original"], sides[side, "audited"], side)
    if sides["incumbent", "original"]["run_ids"] != retained["run_ids"] or \
            any(sides["incumbent", r]["digests"] != retained["digests"][r] for r in ("original", "audited")):
        raise KeepError("the incumbent's summaries aren't the last retained candidate's")
    for side, ref in (("incumbent", cfg["incumbent"]["ref"]), ("candidate", cfg["candidate"]["ref"]),
                      ("look0_runs", cfg["look0_ref"])):
        h, words = skill_words(ref)
        if sides[side, "original"]["skill_hash"] != h:
            raise KeepError("the %s's runs don't match the skill at its commit" % side)
        details[side + "_words"] = words
    diag = cfg.get("diagnostics") or {}
    if details["look"] == 3 and not all((diag.get(side) or {}).get(r) for side in ("incumbent", "candidate")
                                        for r in ("original", "audited")):
        raise KeepError("look 3 needs the bundle arm's diagnostic summaries for both sides, under both rubrics")
    observed, diag_unfinished = set(), []
    for side in diag:
        if side not in ("incumbent", "candidate"):
            raise KeepError("diagnostics are for the incumbent and the candidate")
        ids, grading = {}, {}
        for rubric in ("original", "audited"):
            if diag[side].get(rubric):
                ids[rubric], found, unfinished, grading[rubric] = load_diagnostic(
                    diag[side][rubric], sides[side, "original"]["skill_hash"], rubric, required,
                    "%s diagnostic" % side, sides[side, "original"]["case_hashes"])
                observed |= found
                diag_unfinished += unfinished
        if len(set(map(lambda r: json.dumps(r, sort_keys=True), ids.values()))) > 1:
            raise KeepError("%s diagnostic: the two rubrics summarize different runs" % side)
        if len(set(map(lambda r: json.dumps(r, sort_keys=True), grading.values()))) > 1:
            raise KeepError("%s diagnostic: the two rubrics read different gradings of the run" % side)
    if details["look"] == 1:
        # Look 0 is a look: its criticals, in any arm, name cases for look 1 onward (Part C).
        roster_keys = roster_keys | criticals(sides["look0_runs", "original"]) | \
            criticals(sides["look0_runs", "audited"])
    # Part C: a case on any set that gives a critical answer during the looks joins the roster, in any arm,
    # even in a look that reaches no decision (the ledger carries it through the rerun).
    observed |= {k for side in ("incumbent", "candidate") for rubric in ("original", "audited")
                 for k in criticals(sides[side, rubric])}
    details["observed_criticals"] = sorted(observed)
    details["roster_used"] = sorted(roster_keys)
    invalid = []
    for (side, rubric), merged in sides.items():
        ok, bad = run_valid(merged)
        if not ok:
            invalid.append("%s %s: %s" % (side, rubric, ", ".join(bad)))
    invalid += diag_unfinished
    details["invalid"] = invalid
    if invalid:
        details["decision"] = "no decision"
        return "no decision", details, link["replay"]
    shorter = details["candidate_words"] < details["incumbent_words"]
    keep = True
    for rubric in ("original", "audited"):
        r = compare(rows(sides["incumbent", rubric]), rows(sides["candidate", rubric]),
                    rows(sides["look0_runs", rubric]), roster_keys, unobs, excluded, minimum_met)
        r["kept"] = r["keep"] and (not r["tie"] or shorter)
        details["rubrics"][rubric] = r
        keep = keep and r["kept"]
    decision = "kept" if keep else "rejected"
    details["decision"] = decision
    details["retained"] = ({"ref": details["candidate"], "run_ids": sides["candidate", "original"]["run_ids"],
                            "digests": {r: sides["candidate", r]["digests"] for r in ("original", "audited")}}
                           if keep else retained)
    details["roster_after"] = sorted(roster_keys | observed | link["carried"])
    if details["look"] == 1:
        details["look2"] = look2_line(decision, minimum_met,
                                      {r: rows(sides["incumbent", r]) for r in ("original", "audited")},
                                      {r: rows(sides["candidate", r]) for r in ("original", "audited")})
    # Look 2 is optional (Part C): skipped when the custodian reports no validation change, and below the
    # minimum it runs only after a rejection.
    cand = rows(sides["candidate", "original"])
    details["candidate_validation_rows"] = {k: v for k, v in cand.items() if k.startswith(VALIDATION + "/")}
    counts = mode_counts(details["candidate_validation_rows"], _json(cfg["modes"]), _json(cfg["mode_list"])) \
        if cfg.get("modes") else None
    details["mode_counts"] = counts
    if details.get("look2") == "if-mode":
        # Kept at or above the minimum: look 2 is earned only by a reported mode with 2+ validation non-passes.
        details["look2_earned"] = any(m != "other" for m in (counts or {}))
    details["next_looks"] = [3] if details.get("look2") in ("skip", "fallback-kept") or \
        details.get("look2_earned") is False else NEXT_LOOKS[details["look"]]
    return decision, details, link["replay"]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("roster")
    r.add_argument("--runs", nargs="+", required=True, help="retained run folders, one per set (dev and regression)")
    r.add_argument("--out", required=True)
    z = sub.add_parser("look0")
    z.add_argument("--summary", nargs="+", required=True,
                   help="look 0's outcome summaries under the original rubric, one per set")
    z.add_argument("--audited", nargs="+", required=True, help="the same runs' summaries under the audited rubric")
    z.add_argument("--roster", required=True, help="the frozen named regressions (keep.py roster)")
    z.add_argument("--manifest", required=True,
                   help="the custodian's frozen private manifest: each validation case's family and hash")
    z.add_argument("--out", required=True)
    x = sub.add_parser("exclusions", help="freeze milestone 02's overlap exclusions before look 3 runs")
    x.add_argument("--look0", required=True)
    x.add_argument("--excluded", required=True, help="a JSON list of validation case ids (may be empty)")
    d = sub.add_parser("decide")
    d.add_argument("--config", required=True)
    d.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    if a.cmd != "roster" and os.environ.get(harness.CAPTURE_ENV) != "1":
        print("keep: %s reads private sets: run it through evaluation/private.py" % a.cmd, file=sys.stderr)
        return 2
    try:
        if a.cmd == "roster":
            named = roster(a.runs, pinned_regression())
            harness.atomic_write(harness.private_path(a.out), json.dumps(named, indent=1))
            print("named regressions: %d (%s)" % (len(named), ", ".join(named)))
            never = sorted("%s/%s" % k for d in a.runs for k in ungraded_answers(Path(d)))
            if never:
                print("named because an answer was never validly graded (check them): %s" % ", ".join(never))
        elif a.cmd == "look0":
            import pincheck  # noqa: E402
            try:
                tag_hash = pincheck.release_hash(LOOK0_TAG)
            except pincheck.PinError as e:
                raise KeepError(str(e))
            refuse_alias(a.out, [a.manifest, a.roster] + list(a.summary) + list(a.audited))
            families, hashes = frozen_manifest(a.manifest)
            empty = not any(k.startswith(VALIDATION + "/") for k in families) and not set_cases(VALIDATION)
            required = PUBLIC_SETS if empty else COMPARED
            require_second_grading(required)
            roster_keys = set(_json(a.roster))
            lacking = [k for k in ["regression/" + c for c in pinned_regression()] +
                       ["dev/" + c for c in PUBLISHED_ROSTER] if k not in roster_keys]
            if lacking:
                raise KeepError("the roster lacks named regressions: %s" % ", ".join(lacking))
            with locked_runs(list(a.summary) + list(a.audited)):   # no regrade between check and journal
                orig = load_side(a.summary, "original", "look 0", required)
                aud = load_side(a.audited, "audited", "look 0", required)
                attempts = look0_attempts()
                seen = criticals(orig) | criticals(aud)
                try:
                    out = look0(orig, families, aud, roster_keys, tag_hash, empty, hashes)
                except Look0Invalid:
                    # An invalid look 0 is rerun, but a critical it observed still names its case (Part C).
                    with open(attempts, "a", encoding="utf-8") as fh:
                        fh.write(json.dumps(sorted(seen)) + "\n")
                        fh.flush()
                        os.fsync(fh.fileno())
                    raise KeepError(str(sys.exc_info()[1]))
                earlier = set()
                if attempts.exists():
                    for line in attempts.read_text(encoding="utf-8").splitlines():
                        earlier |= set(json.loads(line))
                out["roster"] = sorted(set(out["roster"]) | earlier)
                out["failed_attempt_criticals"] = sorted(earlier)
                text = json.dumps(out, indent=1, sort_keys=True)
                target = harness.private_path(a.out)
                if target.exists() and target.read_text(encoding="utf-8") != text:
                    # A look 0 file in use names a ledger by its content: overwriting it would strand the chain.
                    raise KeepError("--out already holds a different look 0 file; choose a new file")
                harness.atomic_write(target, text)
            public = [k for k in out["unobservable"] if k.split("/")[0] in PUBLIC_SETS]
            print("unobservable development and regression cases: %s" % (", ".join(public) or "none"))
            print("validation minimum met: %s" % ("yes" if out["minimum_met"] else "no; the fallback rule applies"))
        elif a.cmd == "exclusions":
            l0 = _json(a.look0)
            with open(ledger_path(a.look0), "a+", encoding="utf-8") as fh:
                fcntl.flock(fh, fcntl.LOCK_EX)
                freeze_exclusions(fh, l0, _json(a.excluded))
            print("overlap exclusions frozen")
        else:
            cfg = _json(a.config)
            refuse_alias(a.out, [a.config, cfg["look0"], cfg["previous"], ledger_path(cfg["look0"])] +
                         [x for side in ("incumbent", "candidate", "look0_runs") for r in ("original", "audited")
                          for x in cfg[side][r]] +
                         [x for d in (cfg.get("diagnostics") or {}).values() for v in d.values() for x in v] +
                         [cfg[k] for k in ("modes", "mode_list", "excluded_cases") if cfg.get(k)])
            summaries = [x for side in ("incumbent", "candidate", "look0_runs") for r in ("original", "audited")
                         for x in cfg[side][r]] + \
                [x for d in (cfg.get("diagnostics") or {}).values() for v in d.values() for x in v]
            with locked_runs(summaries):                # the runs' grades can't change before the append
                with open(ledger_path(cfg["look0"]), "a+", encoding="utf-8") as fh:
                    fcntl.flock(fh, fcntl.LOCK_EX)          # one decision at a time, from the chain check to the append
                    decision, details, replay = decide(cfg, read_ledger(fh))
                    text = json.dumps(details, indent=1, sort_keys=True)
                    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
                    if replay is not None and digest != replay:
                        raise KeepError("this look was already decided on other inputs")
                    harness.atomic_write(harness.private_path(a.out), text)
                    if replay is None:
                        append_ledger(fh, {"look": details["look"], "decision": decision,
                                           "candidate": details["candidate"], "previous": details["previous"],
                                           "details": digest, "excluded": details["excluded_cases"],
                                           "criticals": details["observed_criticals"]})
            sys.stdout.write(fixer_report(cfg["look"], decision, details.get("mode_counts"), details.get("look2")))
        return 0
    except KeepError as e:
        print("keep: %s" % e, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
