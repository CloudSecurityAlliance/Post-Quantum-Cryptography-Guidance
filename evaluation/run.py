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
import fcntl
import json
import math
import os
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
CLIENTS_CHANGED = threading.Event()     # set once by any worker; every call that ends after it is discarded




def done_record(path, manifest):
    """True when a record exists for this manifest and is resolved: gradable, or a verified provider block.

    Errors, pauses, privacy holds and inconclusive events are retried on resume (errors at most twice).
    """
    try:
        rec = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    if not isinstance(rec, dict) or not record_matches(rec, path.name, manifest) or not harness.answers_consistent(rec):
        return False
    if harness.verified_block(rec):
        return True
    return harness.gradable(rec.get("ended", "")) and len(rec.get("answers") or []) >= 1


def attempts_dir(path):
    return path.parent / "attempts"


def archive_attempt(path):
    """Move an unresolved record aside before its retry, so no attempt is ever overwritten.

    Archived attempts are named <record stem>.a<n>.json in answers/attempts/, numbered in order.
    """
    adir = attempts_dir(path)
    adir.mkdir(exist_ok=True)
    n = 1
    while (adir / ("%s.a%d.json" % (path.stem, n))).exists():
        n += 1
    dest = adir / ("%s.a%d.json" % (path.stem, n))
    os.replace(path, dest)
    return dest


def archived_attempts(path):
    """This job's archived attempts, oldest first."""
    found = []
    for p in attempts_dir(path).glob("%s.a*.json" % path.stem):
        got = harness.parse_attempt(p.name)
        if got and got[0] == path.stem:
            found.append((got[1], p))
    return [p for _, p in sorted(found)]


# Failures of a call or of the event checker, and an attempt a crash left mid-job (its outcome is unknown).
RETRY_BUDGETED = ("error:", "event_inconclusive:", "in_progress")


def error_attempts(path, manifest):
    """How many of this job's archived attempts, made under this manifest, ended in an error or an
    inconclusive event check (a checker timeout would otherwise replay the case's paid turns forever)."""
    count = 0
    for p in archived_attempts(path):
        try:
            rec = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        ended = str(rec.get("ended", "")) if isinstance(rec, dict) else ""
        if ended.startswith(RETRY_BUDGETED) and ended not in NOT_SENT and record_matches(rec, path.name, manifest):
            count += 1                          # an ending reached before anything was sent costs no retry
    return count


def restored_copy(path):
    """The current record is byte for byte one of the job's archived attempts (an operator restored it)."""
    try:
        raw = path.read_bytes()
    except OSError:
        return False
    return any(p.read_bytes() == raw for p in archived_attempts(path))


def quarantine(path):
    """Move another run's file out of the way, without deleting it. Returns its new path."""
    qdir = path.parent / "foreign"
    qdir.mkdir(exist_ok=True)
    n = 1
    while (qdir / ("%s.%d.json" % (path.stem, n))).exists():
        n += 1
    dest = qdir / ("%s.%d.json" % (path.stem, n))
    os.replace(path, dest)
    return dest


def plan_jobs(out, manifest):
    """Jobs to run now, after archiving any unresolved record they would overwrite.

    A job whose current record is an error or an inconclusive event check, after MAX_ERROR_RETRIES such
    archived attempts, is left unresolved. Another run's record at a job's path (a different run id) is moved
    to answers/foreign/, never overwritten. A file whose owner can't be told (unreadable, not a record, or
    this run's id with fields that don't fit, or answers that don't match its own call log) might hold an
    answer of this run, so nothing is changed and the resume is refused until someone looks at it.
    Retired cases are left out. Every other job to run passes retry_gate first, while its current record is still in
    place: a failed call is sent again only after a person resolved it (#169), and nothing is archived before that.
    Returns (todo, exhausted, quarantined).
    """
    found, unknown = [], []
    for j in manifest["jobs"]:
        job = tuple(j)
        if job[1] in harness.RETIRED_CASES:
            continue
        path = out / "answers" / harness.record_name(job)
        if done_record(path, manifest):
            continue
        rec, kind = None, "missing"
        if path.exists():
            try:
                rec = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                rec = None
            if isinstance(rec, dict) and record_matches(rec, path.name, manifest) and harness.answers_consistent(rec):
                kind = "ours"
            elif isinstance(rec, dict) and rec.get("run_id") is not None and rec.get("run_id") != manifest["run_id"]:
                kind = "foreign"
            else:
                unknown.append(path.name)
                continue
        found.append((job, path, rec, kind))
    if unknown:
        raise SystemExit("%d answer files can't be matched to this run or another; look at them before resuming: %s"
                         % (len(unknown), ", ".join(sorted(unknown)[:10])))
    todo, exhausted, quarantined, candidates = [], [], [], []
    for job, path, rec, kind in found:
        if kind == "foreign":               # moved aside first: another run's ending never gates this run's job
            quarantined.append(quarantine(path))
            kind = "missing"
        if kind == "ours":
            if rec.get("ended") == "privacy_review":
                exhausted.append(job)       # held: stays as it is until someone reviews it (see the README)
                continue
            if not restored_copy(path) and str(rec.get("ended", "")).startswith(RETRY_BUDGETED) and \
                    rec.get("ended") not in NOT_SENT and error_attempts(path, manifest) >= harness.MAX_ERROR_RETRIES:
                exhausted.append(job)
                continue
        candidates.append((job, path, rec, kind))
    allowed = set(retry_gate(out, [c[0] for c in candidates]))   # may stop here for a person's resolution
    for job, path, rec, kind in candidates:
        if job not in allowed:
            exhausted.append(job)           # blocked, or out of retries: left unresolved
            continue
        if kind == "ours":
            if restored_copy(path):
                path.unlink()               # a restored copy of an archived attempt: already kept, not a new one
            else:
                archive_attempt(path)
        todo.append(job)
    return todo, exhausted, quarantined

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
    """Record a failed call: evidence in the run folder, then the per-user marker. If neither can be written, say so
    in the record, which is still kept; a record that ended in a failed call is never resent without a person's
    resolution, so this fails closed (issue 169)."""
    try:
        harness.record_failure(*a, **k)
    except OSError as exc:
        metas.append({"marker_error": repr(exc)[:200]})


def run_job(job, out_dir, manifest, budget, max_budget, answer_fn=None, event_fn=None, versions_fn=None):
    """Run one job and always write its record. Returns (record name, ended).

    Before each call the client versions are compared with the manifest's (#138). A change, such as a
    CLI updating itself mid-run, stops every worker; the record ends "stopped:clients_changed".
    The first failed call stops every worker and is recorded for a person to resolve (#169).
    """
    set_name, case_id, client, arm, rep = job
    answer_fn = answer_fn or default_answer
    config_text = (manifest.get("client_settings") or {}).get("codex_config")   # the snapshot the manifest pins
    holds = harness.Holds.at(out_dir / "privacy-holds.json")   # one ledger shared by every worker
    attempt_id = secrets.token_hex(8)       # two attempts never have identical bytes, even failing alike
    versions_fn = versions_fn or clients.versions
    pinned_versions = (manifest.get("client_settings") or {}).get("versions")

    def clients_changed():
        """Client versions only move forward during a run: an update doesn't revert. So a probe after a call
        that still shows the pinned versions proves the call ran under them, and one that doesn't, or a
        change another worker saw first, discards the call's completion."""
        if CLIENTS_CHANGED.is_set():
            return True                             # another worker saw it, perhaps while this call ran
        if pinned_versions is not None and versions_fn() != pinned_versions:
            CLIENTS_CHANGED.set()
            STOP.set()                              # answers in one run come from one client version
            return True
        return CLIENTS_CHANGED.is_set()             # seen by another worker during this probe

    checked = {}        # what this job's own checks passed, once they have: every later call rechecks it

    def refused_entry():
        """Why no further call may start now, or None. Checked just before every model or event call, and
        before each automatic retry; clients_changed() is checked again after each call, since an update
        can land while it runs. A policy date passing mid-job stops the run here (issue 171)."""
        if CLIENTS_CHANGED.is_set():
            return "stopped:clients_changed"
        if STOP.is_set() or harness.halted():       # across processes too
            return "stopped"
        if checked:
            problem = harness.policy_problem(set_name, case_id, checked["case"]) or (
                harness.skills_problem(checked["snapshot"]) if checked["snapshot"] is not None else None)
            if problem:
                STOP.set()                          # what was sent had a current check; nothing more is sent
                metas.append({"policy": problem})
                print("STOPPED: %s" % problem, flush=True)
                return "stopped"
        return "stopped:clients_changed" if clients_changed() else None

    def may_send():
        return refused_entry() is None

    event_fn = event_fn or (lambda q, m: check_event(q, m, config_text=config_text, holds=holds,
                                                     may_send=may_send, wait=STOP.wait))

    def record(ended_now):
        return {"run_id": manifest["run_id"], "attempt_id": attempt_id, "case": case_id, "set": set_name,
                "client": client, "arm": arm,
                "repeat": rep, "entry": inp["entry"], "skill_hash": manifest["skill_hash"],
                "case_hash": manifest["case_hashes"].get("%s/%s" % (set_name, case_id)),
                "turns_sent": [t["text"] for t in turns[: len(answers)]], "answers": list(answers),
                "ended": ended_now, "meta": list(metas),
                "privacy_hits": len(harness.privacy_hits("\n".join(answers))),
                "tool_markup": sum(1 for m in metas if m and m.get("tool_markup")),
                "finished": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}
    path = out_dir / "answers" / harness.record_name(job)

    def save(state):
        """Write the record. If it can't be written, an answer may be lost, and a passing retry must not
        stand in for it: the run stops and is marked, and it can't be resumed or reported."""
        try:
            harness.atomic_write(path, json.dumps(record(state), indent=1, ensure_ascii=False))
        except Exception:                       # not only OSError: an answer that can't be encoded is lost too
            STOP.set()
            harness.trip_guard(out_dir, harness.WRITE_GUARD, harness.WRITE_FAILED,
                               "an answer record couldn't be written")
            raise
    inp, turns, answers, metas, ended = {"entry": None}, [], [], [], "completed"
    sending = False
    profile = None
    if STOP.is_set() or harness.halted():       # before any setup: a queued job sends nothing, copies no login,
        return harness.record_name(job), "stopped"     # and leaves its earlier record as it was
    try:
        h, inp, grd = harness.snapshot_case(set_name, case_id)     # one read: the bytes hashed are the bytes sent
        if h != manifest["case_hashes"].get("%s/%s" % (set_name, case_id)):
            STOP.set()                                  # a mid-run case edit would mix versions under one hash
            raise SkillsChanged("case %s/%s changed since this run started" % (set_name, case_id))
        problem = harness.policy_problem(set_name, case_id, h)     # a policy date can pass mid-run (issue 171)
        if problem:
            STOP.set()
            raise harness.PolicyUnchecked(problem)
        turns = inp["turns"]
        skill = None
        if arm != "baseline":
            got, snapshot = harness.read_skills()           # one read: the bytes hashed are the bytes sent
            if got != manifest["skill_hash"]:
                STOP.set()                                  # a mid-run edit would mix candidates under one hash
                raise SkillsChanged("skills changed since this run started")
            problem = harness.skills_problem(snapshot)      # a policy date can pass mid-run (issue 171)
            if problem:
                STOP.set()
                raise harness.PolicyUnchecked(problem)
            skill = harness.skill_text(arm, inp["entry"], snapshot)
        # Each skill file is screened on its own too, so a skill held in one arm stays held inside the bundle.
        if skill and holds.blocked(skill, *[t for t in snapshot.values() if t in skill]):
            ended = "privacy_review"            # held for review; nothing is sent
        if client == "codex":
            profile = clients.CodexProfile(skill, settings=clients.CODEX_ANSWER, config_text=config_text)
        # The attempt is on disk before its first call, so a crash mid-call still leaves its trace; a resume
        # treats that trace as a failed call (its outcome is unknown), which waits for a person (#169).
        save("in_progress")
        sending = True                          # from here on, an exception may follow a sent turn
        checked.update(case=h, snapshot=snapshot if skill else None)
        for i, turn in enumerate(turns if ended == "completed" else []):
            if STOP.is_set() or harness.halted():
                ended = "stopped"
                break
            ev = turn.get("requires_event")
            if ev:
                if holds.blocked(answers[-1]):
                    ended = "privacy_review"     # not sent to the event checker, now or on a later attempt
                    break
                why = refused_entry()           # right before the send, across processes
                if why:
                    ended = why
                    break
                verdict, emeta = event_fn(grd["events"][ev], answers[-1])
                metas.append({"event_check": ev, "verdict": verdict, **emeta})
                if emeta.get("stopped"):        # the run stopped before an automatic retry: not a failed call
                    ended = refused_entry() or "stopped"
                    break
                if emeta.get("event_error") == "privacy screen":
                    ended = "privacy_review"     # the checker withheld the call; not a failure to retry
                    break
                if "event_meta" in emeta and (emeta["event_meta"].get("ok") is not True or emeta.get("event_error")
                                              or verdict not in ("yes", "no")):
                    # The checker's call failed or gave no usable answer, maybe a refusal: send nothing more.
                    # Recorded before the version probe, so a client change never hides a failed call.
                    STOP.set()
                    _mark(metas, out_dir, harness.record_name(job),
                                             dict(emeta["event_meta"], verdict=verdict, event_error=emeta.get("event_error")),
                                             case=case_id, ref=attempt_id, step="event check %s" % ev)
                    ended = "event_inconclusive:%s" % ev
                    break
                if clients_changed():
                    ended = "stopped:clients_changed"
                    break
                if verdict == "no":
                    ended = "event_not_met:%s" % ev
                    break
                if verdict != "yes":
                    ended = "event_inconclusive:%s" % ev
                    break
            prompt = harness.build_prompt(turns, answers)
            if holds.blocked(prompt, skill, *[t["text"] for t in turns[: len(answers) + 1]], *answers):
                ended = "privacy_review"
                break
            why = refused_entry()               # right before the send, across processes
            if why:
                ended = why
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
                ended = refused_entry() or "stopped"
                break
            if meta.get("ok") is not True:
                # Recorded before the version probe, so a client change never hides a failed call.
                blocked = harness.provider_intervention(meta)
                ended = ("provider_block:%s" % blocked) if blocked else "error:%s" % (meta.get("error") or "call_not_ok")
                STOP.set()                      # any failed call may be a provider block: every worker stops,
                _mark(metas, out_dir, harness.record_name(job), meta, case=case_id, ref=attempt_id)   # no resume until resolved
                break
            answers.append(text)
            # Checkpoint at once, before anything else can fail (version probes): if the process dies,
            # this answer survives to be archived and checked.
            save("in_progress")
            if clients_changed():
                ended = "stopped:clients_changed"   # an answer is kept for its critical check; unresolved
                break
    except harness.BudgetPause as exc:
        ended = "paused"
        metas.append({"pause": str(exc)})
        STOP.set()
    except Exception as exc:  # noqa: BLE001 - recorded, never lost
        ended = "error:%s" % type(exc).__name__
        metas.append({"exception": repr(exc)[:300]})
        STOP.set()                              # an unexplained failure stops the run rather than moving on
        before_any_send = not sending and isinstance(exc, (harness.RetiredCase, SkillsChanged, harness.PolicyUnchecked))
        if not before_any_send:                 # it may have followed a sent turn: a failed call, budgeted
            if ended in NOT_SENT:
                ended += ":after_send"
            _mark(metas, out_dir, harness.record_name(job), {"error": repr(exc)[:200]}, case=case_id, ref=attempt_id)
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
                                             case=case_id, ref=attempt_id, step="profile cleanup")
                # The first error, a provider block or a privacy hold stays the ending; cleanup is in the meta.
                if not ended.startswith(("error:", "provider_block:")) and ended != "privacy_review":
                    ended = "error:cleanup"
    if holds.write_failed:
        STOP.set()                      # the ledger can't be trusted to keep holds: no more sends this run
        harness.mark_hold_failure(out_dir)
    name = path.name
    try:
        save(ended)                             # a record that can't be written trips the write guard
    except BaseException:
        STOP.set()                              # a record that can't be kept stops every worker
        raise
    if ended == "completed" or ended.startswith("event_not_met:"):   # every send succeeded
        harness.record_success(out_dir, name)
    return name, ended


NOT_SENT = ("error:SkillsChanged", "error:RetiredCase", "error:PolicyUnchecked")   # reached before anything was sent


def ended_in_failed_call(rec):
    """The record ended on a failed model call (or an error that may have followed one), not on a stop or pause."""
    ended = str(rec.get("ended", ""))
    if ended.startswith("error:"):
        return ended not in NOT_SENT
    if ended.startswith("provider_block:"):
        return True
    if ended == "in_progress":                  # the process died with a call perhaps in flight: outcome unknown
        return True
    if ended.startswith("event_inconclusive:"):
        return any(isinstance(m, dict) and "event_meta" in m and (
            (m.get("event_meta") or {}).get("ok") is not True or m.get("event_error")
            or m.get("verdict") not in ("yes", "no")) for m in rec.get("meta") or [])
    return False


def retry_gate(out, todo):
    """A failed call is sent again only after a person has recorded an "unrelated" resolution for each failure the
    run folder's evidence holds, at most MAX_RETRIES times (issue 169). A record that ended in a failed call counts
    as at least one failure, so a record from before the evidence existed needs a resolution too."""
    allowed, unresolved, exhausted, blocked = [], [], [], []
    for job in todo:
        path = out / "answers" / harness.record_name(job)
        try:
            rec = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
        except (OSError, ValueError):
            rec = {"ended": "error:unreadable record"}   # can't tell what happened: a person decides
        failed = ended_in_failed_call(rec)
        attempt = rec.get("attempt_id") if isinstance(rec, dict) else None
        if failed and attempt and attempt not in harness.failure_refs(out, path.name):
            # A failure with no evidence of its own, such as a crash that left the record in_progress: recorded
            # now, against this attempt, so it waits for a person, and a later crash needs a new resolution.
            harness.record_failure(out, path.name, {"error": "ended %s with no failure recorded; a call may have "
                                                             "been in flight" % rec.get("ended")},
                                   case=rec.get("case"), step="resume", ref=attempt)
        state, open_ = harness.failure_gate(out, path.name, at_least=1 if failed else 0)
        if state in ("clean", "allowed"):
            allowed.append(job)
        elif state == "blocked":
            blocked.append(path.name)           # a provider block: never sent again
        elif state == "unresolved":
            unresolved.append((path.name, open_))
        else:
            exhausted.append(path.name)
    if unresolved:
        raise SystemExit(harness.needs_resolution(out, unresolved))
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


def _require_skills_checked(manifest, new=False):
    """Refuse a run that would send skill text without a passing usage-policy check of its exact bytes (issue 171).
    Baseline jobs send no skill text."""
    if any(j[3] != "baseline" for j in manifest["jobs"]):
        h, snapshot = harness.read_skills()             # one read: the version checked is the manifest's
        if h != manifest["skill_hash"]:
            raise SystemExit("skills changed while the run was being set up; start it again" if new else
                             "skills changed since this run's manifest was built; use a new --out")
        problem = harness.skills_problem(snapshot)
        if problem:
            raise SystemExit(problem)


def build_manifest(a, ids):
    seed = a.seed if a.seed is not None else random.SystemRandom().randrange(1 << 30)
    jobs = []
    hashes = {}
    for cid in ids:
        h, _, grd = harness.snapshot_case(a.set, cid)     # one read: repeats and hash describe the same version
        problem = harness.policy_problem(a.set, cid, h)       # the version hashed is the version checked
        if problem:
            raise SystemExit(problem)
        hashes["%s/%s" % (a.set, cid)] = h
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
            "case_hashes": hashes,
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
    harness.require_private_capture(a.set, a.out)       # before anything touches the disk
    harness.require_private_terms()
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
    CLIENTS_CHANGED.clear()
    out = Path(a.out)
    harness.check_failed_call_marker(out)
    (out / "answers").mkdir(parents=True, exist_ok=True)
    lock = open(out / ".lock", "w")     # one runner per --out, held from before the manifest is read or made
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        lock.close()
        raise SystemExit("another runner is using %s" % out)
    try:
        return _resume(a, out)
    finally:
        lock.close()


def _resume(a, out):
    """Create or check the manifest, then run what's left. Called with the run folder's lock held."""
    try:
        harness.Holds.at(out / "privacy-holds.json").load()     # a damaged ledger stops the run before any send
    except RuntimeError as exc:
        raise SystemExit(str(exc))
    mpath = out / "manifest.json"
    harness.check_hold_marker(out)
    harness.check_write_marker(out)
    harness.prepare_hold_guard(out)
    harness.prepare_guard(out, harness.WRITE_GUARD)
    if mpath.exists():
        manifest = json.loads(mpath.read_text(encoding="utf-8"))
        harness.require_private_capture([manifest.get("set")] + [j[0] for j in manifest.get("jobs", [])], out)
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
        for s, c in harness.manifest_cases(manifest):     # the jobs too, not only the hashes: they drive the sends
            problem = harness.policy_problem(s, c, (manifest.get("case_hashes") or {}).get("%s/%s" % (s, c)))
            if problem:
                raise SystemExit(problem)
        _require_skills_checked(manifest)
    else:
        ids = [c for c in a.cases.split(",") if c] or harness.list_cases(a.set)
        manifest = build_manifest(a, ids)
        _require_skills_checked(manifest, new=True)   # before the manifest is written: a refused run leaves none
        harness.atomic_write(mpath, json.dumps(manifest, indent=1))
    retired = [tuple(j) for j in manifest["jobs"] if j[1] in harness.RETIRED_CASES]
    if retired:
        print("retired cases, never sent: %d jobs skipped (%s)" % (len(retired), sorted({j[1] for j in retired})))
    todo, exhausted, quarantined = plan_jobs(out, manifest)
    if quarantined:
        print("moved %d other runs' files to answers/foreign/" % len(quarantined), flush=True)
    budget = harness.Budget(spent=a.spent, stop_at=a.stop_at)
    print("jobs: %d of %d to run, seed %d; left unresolved (held, blocked or out of retries): %d"
          % (len(todo), len(manifest["jobs"]), manifest["seed"], len(exhausted)), flush=True)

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
                        harness.record_failure(out, harness.record_name(futs[f]), {"error": repr(exc)[:200]},
                                               case=futs[f][1])
                    print("ERROR %r in %s" % (exc, harness.record_name(futs[f])), flush=True)
                    ex.shutdown(cancel_futures=True)    # cancelled futures never reach as_completed: leave the loop
                    break
                print("%-28s %s" % (ended, name), flush=True)
        except BaseException:                   # Ctrl-C: maybe the operator saw a flag; nothing queued is sent
            STOP.set()
            ex.shutdown(wait=False, cancel_futures=True)
            harness.record_failure(out, "interrupted", {"error": "the operator stopped the run"}, step="interrupt")
            raise
    problems = sum(1 for j in manifest["jobs"] if j[1] not in harness.RETIRED_CASES
                   and not done_record(out / "answers" / harness.record_name(tuple(j)), manifest))
    print("spent (Claude, API-equivalent): $%.2f; reserved after run: $%.2f%s" %
          (budget.spent, budget.reserved, "; PAUSED at the approved boundary" if budget.paused else ""))
    print("manifest jobs without a resolved record (errors, pauses, privacy holds, inconclusive events): %d"
          % problems)
    if harness.report_failed_call(out):
        return 3
    return 0 if problems == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
