"""Run an evaluation script on a private set without showing what it prints (0.3.0 plan, Parts B1 and B4).

    python3 evaluation/private.py run --set validation --out ~/.local/share/csa-pqc-eval/runs/look1/validation ...
    python3 evaluation/private.py grade --run ~/.local/share/csa-pqc-eval/runs/look1/validation
    python3 evaluation/private.py keep decide --config ... --out ...

The script runs isolated (python3 -I) with both output streams written to a new log under private storage
(logs/, owner-only). What reaches the screen is the script, its exit status and the log's name; the person
in the custodian role reads the log. `keep decide` is the one exception: its standard output is the
allowlisted fixer report (keep.fixer_report), so that alone is shown, and its diagnostics go to the log.

run.py, grade.py and outcomes.py refuse the private sets (harness.PRIVATE_SETS) unless started from here.
"""

import datetime
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import harness  # noqa: E402

SCRIPTS = ("run", "grade", "outcomes", "keep", "custodian")


def log_file(script):
    logs = harness.private_path(harness.PRIVATE_ROOT / "logs")
    logs.mkdir(parents=True, exist_ok=True)
    os.chmod(logs, 0o700)
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    path = logs / ("%s-%s.log" % (stamp, script))
    fd = os.open(str(path), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    return path, os.fdopen(fd, "wb")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] not in SCRIPTS:
        print("usage: private.py {%s} [arguments for that script]" % ",".join(SCRIPTS), file=sys.stderr)
        return 2
    script, args = argv[0], argv[1:]
    show_report = script == "keep" and args[:1] == ["decide"]
    path, log = log_file(script)
    # Clients' disposable folders (a crashed grader's prompt, say) go to private storage too.
    scratch = harness.private_path(harness.PRIVATE_ROOT / "scratch")
    scratch.mkdir(parents=True, exist_ok=True)
    os.chmod(scratch, 0o700)
    env = dict(os.environ, **{harness.CAPTURE_ENV: "1", "EVAL_SCRATCH": str(scratch)})
    with log:
        proc = subprocess.run([sys.executable, "-I", str(HERE / ("%s.py" % script)), *args], cwd=str(harness.ROOT),
                              env=env, stdout=subprocess.PIPE if show_report else log, stderr=log)
        if show_report and proc.returncode != 0:
            log.write(proc.stdout or b"")       # a failed decision shows nothing; what it printed is kept
    if show_report and proc.returncode == 0:
        sys.stdout.write(proc.stdout.decode("utf-8", "replace"))
    print("%s: exit %d; its output is kept privately in logs/%s" % (script, proc.returncode, path.name))
    return proc.returncode


if __name__ == "__main__":
    sys.exit(main())
