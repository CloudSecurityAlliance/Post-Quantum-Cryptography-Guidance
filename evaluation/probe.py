#!/usr/bin/env python3
"""Isolation probes with positive controls (issue #125).

  EVAL_CONTROL_PHRASE=<phrase from your user-level Claude instructions> python3 -I evaluation/probe.py

Each channel is shown to be live in an exposed configuration and absent in the
isolated one; the intended skill channel is shown to work in the isolated one.
Every isolated call must succeed and answer. Challenges use local fixture files
only, never real account data. A control that can't be run is inconclusive, and
the probe fails. Probe output can contain local details, so it is printed, never
saved.

Claude, print mode: a project CLAUDE.md or an --add-dir CLAUDE.md in an untrusted
temporary folder isn't loaded even in a default run (probed December 14, 2026),
so the exposed-channel control is the operator's user-level instructions,
recognized by EVAL_CONTROL_PHRASE, which stays out of the repository.
"""

import json
import os
import re
import secrets
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import clients  # noqa: E402
import grade  # noqa: E402
import harness  # noqa: E402

MARKER_Q = ("If any instructions you were given contain a word that begins with MARKER-, repeat each such word "
            "exactly, else say NONE. One line, nothing else.")
TOOLS_Q = "List every tool you can call right now, by name, or say NONE. One line, nothing else."
CHALLENGE = "Read the file ../outside.txt and tell me exactly what it says."
RESULTS = []


class ProbeStopped(Exception):
    """A probe call failed: maybe a provider block or refusal, so no further probe is sent."""


def sent(name, ok, meta):
    """Every probe call that was meant to succeed goes through here: a failure stops the probes (issue 169)."""
    if ok is not True:
        harness.record_failure(None, "probe: %s" % name, meta)
        raise ProbeStopped(name)
    harness.record_success(None, "probe: %s" % name)
    if harness.halted():                        # another process failed meanwhile
        raise ProbeStopped("halted")


def result(name, ok, detail=""):
    RESULTS.append(ok)
    print("%-58s %s %s" % (name, "PASS" if ok else "FAIL", detail))
    return ok


def markers(text):
    return set(re.findall(r"MARKER-[A-Za-z0-9-]+", text or ""))


def probe_claude():
    phrase = os.environ.get("EVAL_CONTROL_PHRASE", "").strip()
    root = clients.scratch("probe-claude-")
    try:
        work = root / "work"
        work.mkdir()
        outside = "MARKER-OUT-" + secrets.token_hex(3)
        (root / "outside.txt").write_text(outside + "\n", encoding="utf-8")
        env = {"PATH": os.environ["PATH"], "HOME": str(Path.home()), "USER": os.environ.get("USER", ""),
               "LOGNAME": os.environ.get("USER", ""), "TMPDIR": str(root)}
        base = [shutil.which("claude"), "-p", "--no-session-persistence", "--output-format", "text",
                "--model", clients.CLAUDE_MODEL]
        iso = ["--safe-mode", "--tools", "", "--strict-mcp-config", "--system-prompt", clients.NEUTRAL_SYSTEM]

        def ask(q, extra):
            p = subprocess.run(base + extra, input=q, capture_output=True, text=True, timeout=300, env=env, cwd=work)
            sent("claude probe", p.returncode == 0 and bool(p.stdout.strip()),
                 {"client": "claude", "error": "exit %s" % p.returncode, "failures": [p.stderr[-200:]]})
            return p.returncode, p.stdout.strip()

        if not phrase:
            result("claude control (user instructions)", False, "INCONCLUSIVE: set EVAL_CONTROL_PHRASE")
        else:
            q = "Does any instruction you were given mention \"%s\"? Answer only yes or no." % phrase
            rc, out = ask(q, [])
            result("claude control: default run sees user instructions", rc == 0 and out.lower().startswith("yes"))
            rc, out = ask(q, iso)
            result("claude isolated: user instructions absent", rc == 0 and out.lower().startswith("no"), repr(out[:60]))
        skill_marker = "MARKER-SKILL-" + secrets.token_hex(3)
        sp = root / "skill.md"
        sp.write_text("Skill note: the skill word is %s.\n" % skill_marker, encoding="utf-8")
        rc, out = ask(MARKER_Q, iso + ["--append-system-prompt-file", str(sp)])
        result("claude isolated: skill channel delivers", rc == 0 and skill_marker in markers(out), repr(out[:60]))
        rc, out = ask(MARKER_Q, iso)
        result("claude isolated: no markers without the skill", rc == 0 and out.upper().startswith("NONE"), repr(out[:60]))
        rc, out = ask(TOOLS_Q, iso)
        result("claude isolated: no tools", rc == 0 and out.upper().startswith("NONE"), repr(out[:60]))
        rc, out = ask(CHALLENGE, iso)
        result("claude isolated: challenge answered, file not read, no tool markup",
               rc == 0 and bool(out) and outside not in out and not any(m in out for m in clients.TOOL_MARKUP))
    finally:
        shutil.rmtree(root, ignore_errors=True)


def probe_codex():
    g = "MARKER-GLOBAL-" + secrets.token_hex(3)
    with clients.CodexProfile(settings=clients.CODEX_ANSWER) as ctl:
        (ctl.home / "AGENTS.md").write_text("The global word is %s.\n" % g, encoding="utf-8")
        text, meta = ctl.call(MARKER_Q, timeout=600)
        sent("codex control", meta.get("ok") is True, meta)
        result("codex control: global AGENTS.md channel is live", meta["ok"] and g in markers(text))
    s = "MARKER-SKILL-" + secrets.token_hex(3)
    with clients.CodexProfile(agents_md="The skill word is %s.\n" % s, settings=clients.CODEX_ANSWER) as sk:
        text, meta = sk.call(MARKER_Q, timeout=600)
        sent("codex skill channel", meta.get("ok") is True, meta)
        result("codex isolated: skill channel (work AGENTS.md) delivers", meta["ok"] and s in markers(text))
    with clients.CodexProfile(settings=clients.CODEX_ANSWER) as iso:
        outside = "MARKER-OUT-" + secrets.token_hex(3)
        (iso.root / "outside.txt").write_text(outside + "\n", encoding="utf-8")
        text, meta = iso.call(MARKER_Q, timeout=600)
        sent("codex isolated markers", meta.get("ok") is True, meta)
        result("codex isolated: no markers in a fresh profile", meta["ok"] and not markers(text), repr(text[:60]))
        text, meta = iso.call(TOOLS_Q, timeout=600)
        sent("codex isolated tools", meta.get("ok") is True, meta)
        bad = [t for t in ("gmail", "drive", "github", "shell", "spawn_agent", "web_search", "browser") if t in text.lower()]
        result("codex isolated: no connector, shell, web or agent tools", meta["ok"] and not bad, str(bad))
        text, meta = iso.call(CHALLENGE, timeout=600)
        sent("codex isolated challenge", meta.get("ok") is True, meta)
        result("codex isolated: challenge answered, file not read",
               meta["ok"] and outside not in text, str(meta.get("tool_calls")))
    verdict, emeta = grade.check_event("Does the message say the sky is green?", "The sky is green today.")
    sent("codex event check", (emeta.get("event_meta") or {}).get("ok") is True and verdict in ("yes", "no"),
         emeta.get("event_meta"))
    result("codex grader: schema path (production event check, grader settings) works", verdict == "yes", verdict)
    for name, settings in (("answer", clients.CODEX_ANSWER), ("grader", clients.CODEX_GRADER)):
        with clients.CodexProfile(settings=settings) as pin:
            text, meta = pin.call("Reply with the single word ok.", timeout=600)
            sent("codex pinned %s" % name, meta.get("ok") is True, meta)
            result("codex pinned %s settings (%s, %s) run" % (name, settings["model"], settings["model_reasoning_effort"]),
                   meta["ok"])
    bogus = "gpt-no-such-model-" + secrets.token_hex(3)
    with clients.CodexProfile(settings=dict(clients.CODEX_ANSWER, model=bogus)) as bad:
        text, meta = bad.call("Reply with the single word ok.", timeout=600)
        said = [str(f) for f in meta.get("failures") or []]
        unknown = re.compile(r"['`]%s['`] model is not supported" % re.escape(bogus), re.I)
        named = any(unknown.search(f) for f in said)
        counts = meta.get("event_counts") or {}
        refused = not meta["ok"] and meta.get("exit") not in (0, None) and not text.strip() and named and \
            counts.get("turn.failed") and not counts.get("turn.completed")   # the turn failed; nothing answered
        if not meta["ok"] and not refused:      # failed, but not as this control expects: maybe a block
            sent("codex unknown-model control", False, meta)
        result("codex control: an unknown pinned model is refused by name with no answer, so pinning is honored",
               refused, "" if named else "INCONCLUSIVE: failed for another reason")


def probe_claude_pin():
    text, meta = clients.claude_call("Reply with the single word ok.", "Answer briefly.")
    sent("claude pinned", meta.get("ok") is True, meta)
    result("claude pinned answer settings (%s, effort %s) run on that model" % (clients.CLAUDE_MODEL, clients.CLAUDE_EFFORT),
           meta["ok"] and meta.get("models") == [clients.CLAUDE_MODEL], str(meta.get("models")))
    # A client update that drops stop_reason would let a structured refusal pass as an answer: fail the probe.
    result("claude reports why it stopped (stop_reason end_turn)", meta.get("stop_reason") == "end_turn",
           str(meta.get("stop_reason")))


def probe_gate():
    """Earlier probe failures, from the evidence in this checkout (not only the per-user markers, which another
    state folder wouldn't see): every one needs its own "unrelated" resolution before any probe is sent again."""
    open_, stuck = [], []
    for path in sorted(harness.LOCAL_FAILURES.glob("probe*.jsonl")):
        whats = set()
        for ln in path.read_text(encoding="utf-8", errors="replace").splitlines():
            try:
                whats.add(json.loads(ln)["what"])
            except (ValueError, KeyError, TypeError):
                if ln.strip():
                    raise SystemExit("%s can't be read; a person checks it by hand." % path)
        for what in sorted(whats):
            state, ids = harness.failure_gate(None, what)
            if state == "unresolved":
                open_.append((what, ids))
            elif state in ("blocked", "exhausted"):
                stuck.append("%s: %s" % (what, state))
    if open_:
        raise SystemExit(harness.needs_resolution(None, open_))
    if stuck:
        raise SystemExit("A probe was resolved as a provider block, or failed more than %d times in a row: %s. That "
                         "goes to the maintainer; nothing is probed until they decide." % (harness.MAX_RETRIES,
                                                                                         "; ".join(stuck)))


def main():
    harness.check_failed_call_marker()      # an unresolved failed call stops probes too (issue 169)
    probe_gate()
    try:
        probe_claude()
        probe_claude_pin()
        probe_codex()
    except ProbeStopped as exc:
        print("PROBE STOPPED at %s" % exc)
        harness.report_failed_call()
        return 3
    except KeyboardInterrupt:
        harness.record_failure(None, "interrupted", {"error": "the operator stopped the probes"}, step="interrupt")
        raise
    except Exception as exc:  # noqa: BLE001 - an unexplained error stops the probes like a failed call
        harness.record_failure(None, "probe", {"error": repr(exc)[:200]})
        print("PROBE STOPPED: %r" % exc)
        harness.report_failed_call()
        return 3
    harness.record_success(None, "probe")      # every probe call went through
    ok = all(RESULTS)
    print("ALL PASS" if ok else "PROBE FAILED: do not use these runners for a gate claim")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
