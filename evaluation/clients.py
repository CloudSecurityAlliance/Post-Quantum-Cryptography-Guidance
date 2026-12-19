"""Isolated calls to the answering and grading command-line tools (issue #125).

Claude: `claude -p --safe-mode` with tools and MCP off, a short neutral chat
system prompt (the same in every arm), a wiped environment and an empty
working directory. Its login stays in the keychain, so HOME is
the real home; --safe-mode disables CLAUDE.md, skills, plugins, hooks and MCP.

Codex: a disposable CODEX_HOME (also used as HOME) holding only a copy of the
login and codex-isolated.toml, an empty working directory, and a read-only
sandbox. The copied login is deleted when the profile closes, including when
setup fails part-way.

probe.py proves both with positive controls before any gate run. Every call
returns meta["ok"]; callers must not use output from a call that isn't ok.
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
CODEX_CONFIG = HERE / "codex-isolated.toml"
# Answers run on a midrange model at medium effort: the maintainer's testing baseline (#125, #150).
CLAUDE_MODEL = "claude-sonnet-5-5"
CLAUDE_EFFORT = "medium"
CODEX_ANSWER = {"model": "gpt-6.2-sol", "model_reasoning_effort": "medium"}
# Grading is a review, so it runs on the strongest model.
CODEX_GRADER = {"model": "gpt-6.3-astra", "model_reasoning_effort": "high"}
INERT_MCP_TOOLS = ("list_mcp_resources", "list_mcp_resource_templates")
BENIGN_CODEX_ERRORS = ("code-mode host is disabled",)
QUIET_ITEM_TYPES = ("agent_message", "reasoning", "error")
NEUTRAL_SYSTEM = ("You are Claude, an AI assistant made by Anthropic, chatting with a user. You can't browse, "
                  "open files or run tools in this conversation.")
TOOL_MARKUP = ("<invoke name=", "antml:invoke", "<function_calls>", "<tool_use")


def scratch(prefix):
    base = os.environ.get("EVAL_SCRATCH") or tempfile.gettempdir()
    return Path(tempfile.mkdtemp(prefix=prefix, dir=base))


def _which(name):
    path = shutil.which(name)
    if not path:
        raise RuntimeError("%s not found on PATH" % name)
    return path


def versions():
    out = {}
    for name in ("claude", "codex"):
        try:
            out[name] = subprocess.run([_which(name), "--version"], capture_output=True, text=True, timeout=60).stdout.strip()
        except Exception as exc:  # noqa: BLE001 - recorded, not fatal
            out[name] = "unavailable: %s" % exc
    return out


def _text(x):
    return x.decode("utf-8", "replace") if isinstance(x, bytes) else (x or "")


def timeout_partial(exc, codex=False):
    """What a timed-out call printed before it was killed. A timeout is retried automatically only if this was
    checked and holds no failure event and no policy wording (harness.benign_failure; issue 169)."""
    import harness                              # the word list lives with the retry rule
    out, err = _text(exc.stdout), _text(exc.stderr)
    worded = bool(harness.POLICY_WORDS.search(out + "\n" + err))
    if not codex:                               # Claude prints its JSON only at the end: any output is content
        return {"partial_checked": True, "partial_chars": len(out) + len(err), "stdout_chars": len(out),
                "partial_flagged": bool(out.strip()) or worded}
    ev = parse_codex_events(out)
    beyond_start = set(ev["event_counts"]) - harness.QUIET_START   # a message, reasoning, a tool: something came back
    return {"partial_checked": True, "partial_chars": len(out) + len(err), "failures": ev["failures"],
            "tool_calls": ev["tool_calls"], "event_counts": ev["event_counts"],
            "partial_flagged": bool(ev["failures"] or ev["tool_calls"] or beyond_start or worded)}


def parse_codex_events(stdout):
    """Summarize codex --json output: tool calls, failures, usage, event counts."""
    tool_calls, failures, warnings, counts, usage, terminal = [], [], [], {}, {}, []
    for line in stdout.splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            ev = json.loads(line)
        except ValueError:
            failures.append("unparseable event line")
            continue
        etype = ev.get("type", "")
        counts[etype] = counts.get(etype, 0) + 1
        if etype in ("turn.failed", "error"):
            failures.append(str(ev.get("error") or ev.get("message") or etype)[:200])
            # Kept whole and structured, for the provider-block check (#151).
            err = ev.get("error") if etype == "turn.failed" else {k: v for k, v in ev.items() if k != "type"}
            terminal.append(err if isinstance(err, dict) else {"raw": str(err)})
        if etype == "turn.completed":
            usage = ev.get("usage") or {}
        item = ev.get("item") or {}
        itype = item.get("type")
        if not itype or etype not in ("item.completed", "item.started"):
            continue
        if itype == "error":
            msg = str(item.get("message", ""))
            (warnings if any(b in msg for b in BENIGN_CODEX_ERRORS) else failures).append(msg[:200])
        elif itype == "mcp_tool_call" and item.get("tool") in INERT_MCP_TOOLS:
            continue
        elif itype not in QUIET_ITEM_TYPES:
            tool_calls.append({"type": itype, "tool": item.get("tool") or item.get("command") or item.get("name")})
    return {"tool_calls": tool_calls, "failures": failures, "warnings": warnings, "event_counts": counts, "usage": usage,
            "terminal_errors": terminal}


class CodexProfile:
    """A disposable Codex home and an empty work directory, for one case.

    `auth_source` defaults to ~/.codex/auth.json; tests pass a fake.
    """

    def __init__(self, agents_md=None, auth_source=None, *, settings, config_text=None):
        self.root = scratch("codex-")
        self.home = self.root / "home"
        self.work = self.root / "work"
        try:
            self.home.mkdir()
            self.work.mkdir()
            src = Path(auth_source) if auth_source else Path.home() / ".codex" / "auth.json"
            data = src.read_bytes()
            fd = os.open(str(self.home / "auth.json"), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
            with os.fdopen(fd, "wb") as fh:
                fh.write(data)
            if not (settings.get("model") and settings.get("model_reasoning_effort")):
                raise ValueError("a Codex profile needs an explicit model and model_reasoning_effort")
            self.settings = dict(settings)
            pinned = "".join('%s = "%s"\n' % (k, v) for k, v in sorted(self.settings.items()))
            # config_text: the snapshot a run or grading pass recorded, so a mid-run edit of the file isn't used.
            base = config_text if config_text is not None else CODEX_CONFIG.read_text(encoding="utf-8")
            (self.home / "config.toml").write_text(pinned + base, encoding="utf-8")
            if agents_md is not None:
                (self.work / "AGENTS.md").write_text(agents_md, encoding="utf-8")
        except BaseException:
            self.close()
            raise

    def keep_output(self):
        """Remove the copied login and keep the rest, so a returned response survives for recovery when it
        couldn't be saved. Returns the folder left behind."""
        try:
            (self.home / "auth.json").unlink()
        except FileNotFoundError:
            pass
        return self.root

    def close(self):
        auth = self.home / "auth.json"
        try:
            auth.unlink()
        except FileNotFoundError:
            pass
        except OSError as exc:
            print("WARNING: could not delete the copied login: %s" % exc, file=sys.stderr)
        shutil.rmtree(self.root, ignore_errors=True)
        if auth.exists() or self.root.exists():
            print("WARNING: could not remove %s" % self.root, file=sys.stderr)
            return False
        return True

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        if not self.close() and exc_type is None:
            raise RuntimeError("disposable Codex profile not fully removed: %s" % self.root)

    def call(self, prompt, timeout=900, schema=None):
        """Run one non-interactive turn. Returns (text, meta); use text only if meta['ok']."""
        out = self.root / ("out-%d.txt" % time.time_ns())
        cmd = [_which("codex"), "exec", "-s", "read-only", "--ephemeral", "--skip-git-repo-check",
               "-C", str(self.work), "-o", str(out), "--json"]
        if schema is not None:
            sp = self.root / ("schema-%d.json" % time.time_ns())
            sp.write_text(json.dumps(schema), encoding="utf-8")
            cmd += ["--output-schema", str(sp)]
        cmd.append("-")
        env = {"PATH": os.environ["PATH"], "HOME": str(self.home), "CODEX_HOME": str(self.home)}
        t0 = time.time()
        try:
            proc = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=timeout, env=env)
        except subprocess.TimeoutExpired as exc:
            return "", {"client": "codex", "ok": False, "error": "timeout", "seconds": round(time.time() - t0, 1),
                        "model": self.settings["model"], "effort": self.settings["model_reasoning_effort"],
                        **timeout_partial(exc, codex=True)}
        ev = parse_codex_events(proc.stdout)
        text = out.read_text(encoding="utf-8") if out.exists() else ""
        ok = proc.returncode == 0 and bool(text.strip()) and not ev["failures"] and not ev["tool_calls"] and \
            ev["event_counts"].get("turn.completed", 0) >= 1
        meta = {"client": "codex", "ok": ok, "exit": proc.returncode, "seconds": round(time.time() - t0, 1),
                "model": self.settings.get("model"), "effort": self.settings.get("model_reasoning_effort"), **ev, "stderr_tail": proc.stderr[-300:] if proc.returncode else ""}
        return text, meta


def pinned_answered(data, model):
    """The pinned model produced the answer: its output tokens cover the answer turn's. A small (Haiku) model may
    also appear, titling the session; any other model means the pin wasn't what answered."""
    usage = data.get("modelUsage") or {}
    answer_tokens = (data.get("usage") or {}).get("output_tokens") or 0
    pinned = (usage.get(model) or {}).get("outputTokens") or 0
    return answer_tokens > 0 and pinned >= answer_tokens and all(m == model or "haiku" in m for m in usage)


def claude_call(prompt, system_append=None, timeout=900, max_budget_usd=2.0, model=CLAUDE_MODEL, effort=CLAUDE_EFFORT):
    """One isolated Claude turn. Returns (text, meta); use text only if meta['ok']."""
    work = scratch("claude-")
    try:
        cmd = [_which("claude"), "-p", "--safe-mode", "--tools", "", "--strict-mcp-config",
               "--no-session-persistence", "--output-format", "json", "--model", model, "--effort", effort,
               "--system-prompt", NEUTRAL_SYSTEM,
               "--max-budget-usd", str(max_budget_usd)]
        if system_append is not None:
            sp = work / "skill.md"
            sp.write_text(system_append, encoding="utf-8")
            cmd += ["--append-system-prompt-file", str(sp)]
        env = {"PATH": os.environ["PATH"], "HOME": str(Path.home()),
               "USER": os.environ.get("USER", ""), "LOGNAME": os.environ.get("USER", ""), "TMPDIR": str(work),
               "DISABLE_AUTOUPDATER": "1"}     # a run's answers come from one client version (#138)
        rundir = work / "cwd"
        rundir.mkdir()
        t0 = time.time()
        try:
            proc = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=timeout,
                                  env=env, cwd=str(rundir))
        except subprocess.TimeoutExpired as exc:
            return "", {"client": "claude", "ok": False, "error": "timeout", "cost_usd": None,
                        "seconds": round(time.time() - t0, 1), "model": model, "effort": effort,
                        **timeout_partial(exc)}
        try:
            data = json.loads(proc.stdout)
        except ValueError:
            data = {"is_error": True}
        text = data.get("result") or ""
        # With tools off a turn is one model call; more than one means something ran.
        # Tools don't exist in this mode, so markup is a flag for review, not a failure:
        # an answer may quote markup a user pasted. num_turns > 1 would mean something ran.
        markup = any(m in text for m in TOOL_MARKUP)
        reported = sorted((data.get("modelUsage") or {}).keys())
        stop_reason = data.get("stop_reason")
        refusal = stop_reason not in (None, "end_turn", "stop_sequence")   # a refusal, or anything unknown, fails
        ok = proc.returncode == 0 and not data.get("is_error") and bool(text.strip()) and not refusal and \
            (data.get("num_turns") or 1) <= 1 and pinned_answered(data, model)
        # is_error stays as reported (None when absent): the reroute signature needs a real False.
        meta = {"client": "claude", "ok": ok,
                **({"error": "refusal" if stop_reason == "refusal" else "stop_reason:%s" % stop_reason} if refusal else {}),
                "exit": proc.returncode, "stop_reason": stop_reason, "seconds": round(time.time() - t0, 1),
                "is_error": data.get("is_error"), "has_result": bool(text.strip()),
                "cost_usd": data.get("total_cost_usd"),
                "model": model, "effort": effort, "models": reported, "usage": data.get("usage"),
                "num_turns": data.get("num_turns"), "tool_markup": markup, "stdout_chars": len(proc.stdout or ""),
                "model_output_tokens": {m: (u or {}).get("outputTokens") for m, u in (data.get("modelUsage") or {}).items()},
                "stderr_tail": proc.stderr[-300:] if proc.returncode else ""}
        return text, meta
    finally:
        shutil.rmtree(work, ignore_errors=True)
