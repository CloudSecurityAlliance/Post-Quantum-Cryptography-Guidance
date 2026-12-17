#!/usr/bin/env python3
"""Run cases against isolated answering models (issue #125).

Example:
  python3 -I evaluation/run.py --set dev --clients claude,codex --arms entry,baseline --out <dir>

Each job is one case x client x arm x repeat. The first invocation writes an
immutable manifest (the shuffled job list, case hashes, skill hash and client
settings) to <dir>/manifest.json; later invocations with the same --out resume
from it and refuse to run if the skills or cases have changed. Every job writes
a record, including on error, by atomic rename. The answering model sees only
the skill for its arm and the user turns up to the current one.
"""

import argparse
import datetime
import json
import math
import random
import secrets
import sys
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import clients  # noqa: E402
import harness  # noqa: E402
from grade import check_event  # noqa: E402

STOP = threading.Event()




def done_record(path, manifest):
    """True when a record exists for this manifest and ended in a gradable state.

    Errors, pauses, privacy holds and inconclusive events are retried on resume.
    """
    try:
        rec = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    return record_matches(rec, path.name, manifest) and harness.gradable(rec.get("ended", "")) and \
        len(rec.get("answers") or []) >= 1


def record_matches(rec, name, manifest):
    """The record belongs to one of this manifest's jobs, for the same skills and case."""
    job = (rec.get("set"), rec.get("case"), rec.get("client"), rec.get("arm"), rec.get("repeat"))
    jobs = {tuple(j) for j in manifest["jobs"]}
    return job in jobs and harness.record_name(job) == name and rec.get("run_id") == manifest["run_id"] and \
        rec.get("skill_hash") == manifest["skill_hash"] and \
        rec.get("case_hash") == manifest["case_hashes"].get("%s/%s" % (rec.get("set"), rec.get("case")))


class SkillsChanged(RuntimeError):
    """The skill files no longer match the hash the run's manifest was built with."""


def _mark(metas, *a, **k):
    """Write a failed-call marker; if it can't be written, say so in the record, which is still kept. A record that
    ended in a failed call is never resent without a person's resolution, so this fails closed (issue 169)."""
    try:
        harness.mark_failed_call(*a, **k)
    except OSError as exc:
        metas.append({"marker_error": repr(exc)[:200]})


def run_job(job, out_dir, manifest, budget, max_budget, answer_fn=None, event_fn=None):
    """Run one job and always write its record. Returns (record name, ended)."""
    set_name, case_id, client, arm, rep = job
    answer_fn = answer_fn or default_answer
    def may_send():                             # right before each send, and each automatic retry, across processes
        return not (STOP.is_set() or harness.halted())

    event_fn = event_fn or (lambda q, m: check_event(q, m, may_send=may_send, wait=STOP.wait))
    inp, turns, answers, metas, ended = {"entry": None}, [], [], [], "completed"
    profile = None
    if STOP.is_set() or harness.halted():       # before any setup: a queued job sends nothing, copies no login,
        return harness.record_name(job), "stopped"     # and leaves its earlier record as it was
    try:
        inp, grd = harness.load_case(set_name, case_id)
        turns = inp["turns"]
        skill = None
        if arm != "baseline":
            got, snapshot = harness.read_skills()           # one read: the bytes hashed are the bytes sent
            if got != manifest["skill_hash"]:
                STOP.set()                                  # a mid-run edit would mix candidates under one hash
                raise SkillsChanged("skills changed since this run started")
            skill = harness.skill_text(arm, inp["entry"], snapshot)
        if harness.privacy_hits(skill or ""):
            raise RuntimeError("skill text failed the privacy screen")
        if client == "codex":
            profile = clients.CodexProfile(skill, settings=clients.CODEX_ANSWER)
        for i, turn in enumerate(turns):
            if STOP.is_set() or harness.halted():
                ended = "stopped"
                break
            ev = turn.get("requires_event")
            if ev:
                hits = harness.privacy_hits(answers[-1])
                if hits:
                    ended = "privacy_review"     # not sent to the event checker
                    break
                if STOP.is_set() or harness.halted():   # checked again right before each send, across processes
                    ended = "stopped"
                    break
                verdict, emeta = event_fn(grd["events"][ev], answers[-1])
                metas.append({"event_check": ev, "verdict": verdict, **emeta})
                if emeta.get("stopped"):        # the run stopped before an automatic retry: not a failed call
                    ended = "stopped"
                    break
                if verdict == "no":
                    ended = "event_not_met:%s" % ev
                    break
                if "event_meta" in emeta and (emeta["event_meta"].get("ok") is not True or emeta.get("event_error")
                                              or verdict not in ("yes", "no")):
                    # The checker's call failed or gave no usable answer, maybe a refusal: send nothing more.
                    STOP.set()
                    _mark(metas, out_dir, harness.record_name(job),
                                             dict(emeta["event_meta"], verdict=verdict, event_error=emeta.get("event_error")),
                                             case=case_id, step="event check %s" % ev)
                if verdict != "yes":
                    ended = "event_inconclusive:%s" % ev
                    break
            prompt = harness.build_prompt(turns, answers)
            if harness.privacy_hits(prompt):
                ended = "privacy_review"
                break
            if STOP.is_set() or harness.halted():   # checked again right before each send, across processes
                ended = "stopped"
                break

            def send():                         # one attempt; each is reserved and charged on its own
                reserved = budget.reserve(max_budget) if client == "claude" else 0.0
                meta = None
                try:
                    text, meta = answer_fn(client, skill, prompt, profile, max_budget)
                finally:
                    if client == "claude":      # unknown cost (raised, timed out) is charged in full
                        budget.commit(reserved, meta.get("cost_usd") if meta else None)
                return text, meta

            text, meta = harness.send_with_retries(send, may_send, wait=STOP.wait)   # plain timeouts retried
            metas.append(meta)
            if meta.get("stopped"):             # the run stopped before an automatic retry: not a failed call
                ended = "stopped"
                break
            if meta.get("ok") is not True:
                ended = "error:%s" % (meta.get("error") or "call_not_ok")
                STOP.set()                      # any failed call may be a provider block: every worker stops,
                _mark(metas, out_dir, harness.record_name(job), meta, case=case_id)   # no resume until resolved
                break
            answers.append(text)
    except harness.BudgetPause as exc:
        ended = "paused"
        metas.append({"pause": str(exc)})
        STOP.set()
    except Exception as exc:  # noqa: BLE001 - recorded, never lost
        ended = "error:%s" % type(exc).__name__
        metas.append({"exception": repr(exc)[:300]})
        STOP.set()                              # an unexplained failure stops the run rather than moving on
        if not isinstance(exc, (harness.RetiredCase, SkillsChanged)):   # neither sends anything; anything else might have
            _mark(metas, out_dir, harness.record_name(job), {"error": repr(exc)[:200]}, case=case_id)
    finally:
        if profile:
            try:
                cleaned = profile.close()
            except Exception as exc:  # noqa: BLE001
                cleaned = False
                metas.append({"cleanup_error": repr(exc)[:200]})
            if not cleaned:                     # a disposable profile (with its copied login) is still on disk
                STOP.set()
                if not harness.open_failure_named(out_dir, harness.record_name(job)):
                    _mark(metas, out_dir, harness.record_name(job), {"error": "profile cleanup failed"},
                                             case=case_id, step="profile cleanup")
                if not ended.startswith("error:"):  # the first error stays the ending; cleanup is in the meta
                    ended = "error:cleanup"
    rec = {"run_id": manifest["run_id"], "case": case_id, "set": set_name, "client": client, "arm": arm, "repeat": rep,
           "entry": inp["entry"], "skill_hash": manifest["skill_hash"],
           "case_hash": manifest["case_hashes"].get("%s/%s" % (set_name, case_id)),
           "turns_sent": [t["text"] for t in turns[: len(answers)]], "answers": answers,
           "ended": ended, "meta": metas,
           "privacy_hits": len(harness.privacy_hits("\n".join(answers))),
           "tool_markup": sum(1 for m in metas if m.get("tool_markup")),
           "finished": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}
    name = harness.record_name(job)
    try:
        harness.atomic_write(out_dir / "answers" / name, json.dumps(rec, indent=1, ensure_ascii=False))
    except BaseException:
        STOP.set()                              # a record that can't be kept stops every worker
        raise
    return name, ended


NOT_SENT = ("error:SkillsChanged", "error:RetiredCase")     # endings reached before anything was sent


def ended_in_failed_call(rec):
    """The record ended on a failed model call (or an error that may have followed one), not on a stop or pause."""
    ended = str(rec.get("ended", ""))
    if ended.startswith("error:"):
        return ended not in NOT_SENT
    if ended.startswith("event_inconclusive:"):
        return any(isinstance(m, dict) and "event_meta" in m and (
            (m.get("event_meta") or {}).get("ok") is not True or m.get("event_error")
            or m.get("verdict") not in ("yes", "no")) for m in rec.get("meta") or [])
    return False


def retry_gate(out, todo):
    """A failed call is sent again only after a person has recorded a resolution naming its record, at most
    MAX_RETRIES times (issue 169). A record from before this rule has no resolution, so it needs one too."""
    allowed, unresolved, exhausted, blocked = [], [], [], []
    for job in todo:
        path = out / "answers" / harness.record_name(job)
        try:
            rec = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
        except (OSError, ValueError):
            rec = {"ended": "error:unreadable record"}   # can't tell what happened: a person decides
        res = harness.resolutions(out, path.name)
        if not res and not ended_in_failed_call(rec):
            allowed.append(job)
            continue
        if any(r in harness.BLOCKS for r in res):
            blocked.append(path.name)           # a provider block: never sent again
        elif "unrelated" not in res:
            unresolved.append(path.name)
        elif res.count("unrelated") > harness.MAX_RETRIES:
            exhausted.append(path.name)
        else:
            allowed.append(job)
    if unresolved:
        raise SystemExit("%d records ended in a failed model call with no recorded resolution, so they aren't sent "
                         "again: %s. A person checks each one; if it wasn't a provider block or refusal, they record "
                         "that with a file %s-<anything>.json in %s holding {\"what\": \"<record name>\", "
                         "\"folder\": \"%s\", \"resolution\": \"unrelated\"}." % (len(unresolved), ", ".join(unresolved),
                                                                   harness.RESOLVED_MARKER, harness.STATE_DIR,
                                                                   harness._folder_key(out)))
    if exhausted:
        print("retried %d times already, left unresolved: %s" % (harness.MAX_RETRIES, ", ".join(exhausted)))
    if blocked:
        print("resolved as provider blocks, never sent again, left unresolved: %s" % ", ".join(blocked))
    return allowed


def default_answer(client, skill, prompt, profile, max_budget):
    if client == "claude":
        return clients.claude_call(prompt, skill, max_budget_usd=max_budget)
    if client == "codex":
        return profile.call(prompt)
    raise ValueError(client)


def build_manifest(a, ids):
    seed = a.seed if a.seed is not None else random.SystemRandom().randrange(1 << 30)
    jobs = []
    for cid in ids:
        _, grd = harness.load_case(a.set, cid)
        reps = a.repeat_safety if (grd.get("safety") and a.repeat_safety) else a.repeats
        for client in a.clients:
            for arm in a.arms:
                for r in range(1, reps + 1):
                    jobs.append([a.set, cid, client, arm, r])
    if not jobs:
        raise SystemExit("no jobs: check --set, --cases and the repeat counts")
    random.Random(seed).shuffle(jobs)
    return {"run_id": secrets.token_hex(8), "set": a.set, "seed": seed, "jobs": jobs, "skill_hash": harness.skill_hash(),
            "selection": selection(a, ids),
            "case_hashes": {"%s/%s" % (a.set, c): harness.case_hash(a.set, c) for c in ids},
            "client_settings": client_settings(),
            "created": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}


def selection(a, ids):
    return {"set": a.set, "cases": list(ids), "clients": a.clients, "arms": a.arms,
            "repeats": a.repeats, "repeat_safety": a.repeat_safety, "max_budget_per_call": a.max_budget_per_call}


def client_settings():
    return {"claude_model": clients.CLAUDE_MODEL, "claude_effort": clients.CLAUDE_EFFORT,
            "codex_answer": clients.CODEX_ANSWER, "codex_grader": clients.CODEX_GRADER, "neutral_system": clients.NEUTRAL_SYSTEM,
            "codex_config": clients.CODEX_CONFIG.read_text(encoding="utf-8"), "versions": clients.versions()}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", required=True)
    ap.add_argument("--cases", default="", help="comma-separated ids; default all in the set")
    ap.add_argument("--clients", default="claude,codex")
    ap.add_argument("--arms", default="entry,baseline")
    ap.add_argument("--repeats", type=int, default=1)
    ap.add_argument("--repeat-safety", type=int, default=0, help="repeats for safety cases (overrides --repeats)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--max-budget-per-call", type=float, default=2.0)
    ap.add_argument("--spent", type=float, default=0.0, help="Claude spend already logged (API-equivalent)")
    ap.add_argument("--stop-at", type=float, default=None, help="approved spend boundary; default the next $100")
    ap.add_argument("--seed", type=int, default=None)
    a = ap.parse_args(argv)
    a.clients = list(dict.fromkeys(c for c in a.clients.split(",") if c))
    a.arms = list(dict.fromkeys(x for x in a.arms.split(",") if x))
    a.cases = ",".join(dict.fromkeys(c for c in a.cases.split(",") if c))
    if not 1 <= a.workers <= 4:
        ap.error("1 to 4 concurrent processes")
    if a.repeats < 1 or a.repeat_safety < 0:
        ap.error("repeats must be positive")
    for name in ("max_budget_per_call", "spent", "stop_at"):
        v = getattr(a, name)
        if v is not None and not (math.isfinite(v) and v >= 0):
            ap.error("--%s must be a finite, non-negative number" % name.replace("_", "-"))
    if a.max_budget_per_call <= 0:
        ap.error("--max-budget-per-call must be positive")
    if set(a.clients) - set(harness.CLIENTS) or set(a.arms) - set(harness.ARMS) or not a.clients or not a.arms:
        ap.error("clients from %s, arms from %s" % (harness.CLIENTS, harness.ARMS))
    STOP.clear()
    out = Path(a.out)
    harness.check_failed_call_marker(out)
    (out / "answers").mkdir(parents=True, exist_ok=True)
    mpath = out / "manifest.json"
    if mpath.exists():
        manifest = json.loads(mpath.read_text(encoding="utf-8"))
        if not {"run_id", "selection", "client_settings"} <= set(manifest):
            raise SystemExit("this run's manifest is from an older harness; use a new --out")
        if manifest["skill_hash"] != harness.skill_hash():
            raise SystemExit("skills changed since this run started; use a new --out")
        sel = manifest["selection"]
        wanted = selection(a, [c for c in a.cases.split(",") if c] or sel["cases"])
        if wanted != sel:
            raise SystemExit("these arguments differ from the run's manifest %s; use a new --out" % sel)
        if client_settings() != manifest["client_settings"]:
            raise SystemExit("client versions or settings changed since this run started; use a new --out")
        for key, h in manifest["case_hashes"].items():
            s, c = key.split("/", 1)
            if c in harness.RETIRED_CASES:      # retired since the run was made: its jobs are skipped below
                continue
            if harness.case_hash(s, c) != h:
                raise SystemExit("case %s changed since this run started; use a new --out" % key)
    else:
        ids = [c for c in a.cases.split(",") if c] or harness.list_cases(a.set)
        manifest = build_manifest(a, ids)
        harness.atomic_write(mpath, json.dumps(manifest, indent=1))
    retired = [tuple(j) for j in manifest["jobs"] if j[1] in harness.RETIRED_CASES]
    if retired:
        print("retired cases, never sent: %d jobs skipped (%s)" % (len(retired), sorted({j[1] for j in retired})))
    todo = retry_gate(out, [tuple(j) for j in manifest["jobs"] if j[1] not in harness.RETIRED_CASES
                            and not done_record(out / "answers" / harness.record_name(tuple(j)), manifest)])
    budget = harness.Budget(spent=a.spent, stop_at=a.stop_at)
    print("jobs: %d of %d to run, seed %d" % (len(todo), len(manifest["jobs"]), manifest["seed"]), flush=True)
    def guarded(job):
        if STOP.is_set() or harness.halted():   # a queued job starts nothing once anything has stopped the run
            return harness.record_name(job), "stopped"
        try:
            return run_job(job, out, manifest, budget, a.max_budget_per_call)
        except BaseException:
            STOP.set()                          # at once, in the worker, before the next queued job can start
            raise

    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        futs = {ex.submit(guarded, j): j for j in todo}
        try:
            for f in as_completed(futs):
                try:
                    name, ended = f.result()
                except Exception as exc:  # noqa: BLE001 - the queue is cancelled, never drained by sending
                    STOP.set()
                    if not harness.open_failure_named(out, harness.record_name(futs[f])):
                        harness.mark_failed_call(out, harness.record_name(futs[f]), {"error": repr(exc)[:200]},
                                                 case=futs[f][1])
                    print("ERROR %r in %s" % (exc, harness.record_name(futs[f])), flush=True)
                    ex.shutdown(cancel_futures=True)    # cancelled futures never reach as_completed: leave the loop
                    break
                print("%-28s %s" % (ended, name), flush=True)
        except BaseException:                   # Ctrl-C: maybe the operator saw a flag; nothing queued is sent
            STOP.set()
            ex.shutdown(wait=False, cancel_futures=True)
            harness.mark_failed_call(out, "interrupted", {"error": "the operator stopped the run"}, step="interrupt")
            raise
    problems = sum(1 for j in manifest["jobs"] if j[1] not in harness.RETIRED_CASES
                   and not done_record(out / "answers" / harness.record_name(tuple(j)), manifest))
    print("spent (Claude, API-equivalent): $%.2f; reserved after run: $%.2f%s" %
          (budget.spent, budget.reserved, "; PAUSED at the approved boundary" if budget.paused else ""))
    print("manifest jobs without a gradable record (errors, pauses, privacy holds, inconclusive events): %d"
          % problems)
    if harness.report_failed_call(out):
        return 3
    return 0 if problems == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
