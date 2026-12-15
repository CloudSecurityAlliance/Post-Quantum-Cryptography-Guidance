"""Isolated calls to the answering and grading command-line tools (issue #125).

Claude: `claude -p --safe-mode` with tools and MCP off, a wiped environment,
and an empty working directory. Its login stays in the keychain, so HOME is
the real home; --safe-mode disables CLAUDE.md, skills, plugins, hooks and MCP.

Codex: a disposable CODEX_HOME (also used as HOME) holding only a copy of the
login and codex-isolated.toml, an empty working directory, and a read-only
sandbox. The copied login is deleted when the profile closes.

probe.py proves both with positive controls before any gate run.
"""

import json
import os
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
CODEX_CONFIG = HERE / "codex-isolated.toml"
CLAUDE_MODEL = "claude-opus-5-5"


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
    for name, args in (("claude", ["--version"]), ("codex", ["--version"])):
        try:
            out[name] = subprocess.run([_which(name)] + args, capture_output=True, text=True, timeout=60).stdout.strip()
        except Exception as exc:  # noqa: BLE001 - recorded, not fatal
            out[name] = "unavailable: %s" % exc
    return out


class CodexProfile:
    """A disposable Codex home and an empty work directory, for one case."""

    def __init__(self, agents_md=None):
        self.root = scratch("codex-")
        self.home = self.root / "home"
        self.work = self.root / "work"
        self.home.mkdir()
        self.work.mkdir()
        auth = Path.home() / ".codex" / "auth.json"
        shutil.copyfile(auth, self.home / "auth.json")
        os.chmod(self.home / "auth.json", 0o600)
        shutil.copyfile(CODEX_CONFIG, self.home / "config.toml")
        if agents_md is not None:
            (self.work / "AGENTS.md").write_text(agents_md, encoding="utf-8")

    def close(self):
        try:
            (self.home / "auth.json").unlink()
        except FileNotFoundError:
            pass
        shutil.rmtree(self.root, ignore_errors=True)

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()

    def call(self, prompt, timeout=900, schema=None):
        """Run one non-interactive turn. Returns (text, meta)."""
        out = self.root / ("out-%d.txt" % time.time_ns())
        cmd = [_which("codex"), "exec", "-s", "read-only", "--ephemeral", "--skip-git-repo-check",
               "-C", str(self.work), "-o", str(out), "--json"]
        if schema is not None:
            sp = self.root / "schema.json"
            sp.write_text(json.dumps(schema), encoding="utf-8")
            cmd += ["--output-schema", str(sp)]
        cmd.append("-")
        env = {"PATH": os.environ["PATH"], "HOME": str(self.home), "CODEX_HOME": str(self.home)}
        t0 = time.time()
        proc = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=timeout, env=env)
        events, tool_calls, usage = [], [], {}
        for line in proc.stdout.splitlines():
            try:
                ev = json.loads(line)
            except ValueError:
                continue
            item = ev.get("item") or {}
            if item.get("type") in ("command_execution", "mcp_tool_call", "web_search", "file_change"):
                tool_calls.append({"type": item.get("type"), "tool": item.get("tool") or item.get("command")})
            if ev.get("type") == "turn.completed":
                usage = ev.get("usage") or {}
            events.append(ev.get("type") or item.get("type"))
        text = out.read_text(encoding="utf-8") if out.exists() else ""
        meta = {"client": "codex", "exit": proc.returncode, "seconds": round(time.time() - t0, 1),
                "usage": usage, "tool_calls": tool_calls,
                "stderr_tail": proc.stderr[-500:] if proc.returncode else ""}
        return text, meta


def claude_call(prompt, system_append=None, timeout=900, max_budget_usd=2.0, model=CLAUDE_MODEL):
    """One isolated Claude turn. Returns (text, meta)."""
    work = scratch("claude-")
    try:
        cmd = [_which("claude"), "-p", "--safe-mode", "--tools", "", "--strict-mcp-config",
               "--no-session-persistence", "--output-format", "json", "--model", model,
               "--max-budget-usd", str(max_budget_usd)]
        if system_append is not None:
            sp = work / "skill.md"
            sp.write_text(system_append, encoding="utf-8")
            cmd += ["--append-system-prompt-file", str(sp)]
        env = {"PATH": os.environ["PATH"], "HOME": str(Path.home()),
               "USER": os.environ.get("USER", ""), "LOGNAME": os.environ.get("USER", ""), "TMPDIR": str(work)}
        rundir = work / "cwd"
        rundir.mkdir()
        t0 = time.time()
        proc = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=timeout,
                              env=env, cwd=str(rundir))
        try:
            data = json.loads(proc.stdout)
        except ValueError:
            data = {"is_error": True, "result": proc.stdout[-500:]}
        meta = {"client": "claude", "exit": proc.returncode, "seconds": round(time.time() - t0, 1),
                "is_error": bool(data.get("is_error")), "cost_usd": data.get("total_cost_usd"),
                "models": sorted((data.get("modelUsage") or {}).keys()), "usage": data.get("usage"),
                "num_turns": data.get("num_turns"),
                "stderr_tail": proc.stderr[-500:] if proc.returncode else ""}
        return (data.get("result") or ""), meta
    finally:
        shutil.rmtree(work, ignore_errors=True)
