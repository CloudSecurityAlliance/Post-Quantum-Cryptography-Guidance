#!/usr/bin/env python3
"""Checks that a change needs no new look (0.3.0 plan, Parts C and D).

  pincheck.py pins OLD NEW --from 0.2.0 --to 0.3.0 [--also OLD_TEXT NEW_TEXT ...]
      Part D.1: the change from commit OLD to commit NEW only moves release pins. In every changed file,
      each release string (the old version, with or without a leading "v", or the old side of an --also
      pair) either stays or becomes its new form, keeping its prefix; nothing else changes. An added,
      deleted, renamed, retyped or mode-changed file is not a pin, and no old pin may remain in the pin
      layouts (PIN_PATHS) at NEW. Prints the release hash: the skill hash (harness.read_skills) at NEW.

  pincheck.py entry OLD NEW
      Part C, late fixes: the entry-arm inputs are byte-identical at OLD and NEW, so the entry arm can't
      see the change: the files it sends (harness.ENTRY_SKILLS) and what builds and sends the prompt.

Exit 0 when the check holds, 1 when it doesn't, 2 on an error. Standard library only.
"""

import argparse
import hashlib
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import harness  # noqa: E402

ROOT = harness.ROOT


class PinError(Exception):
    pass


def git(*args):
    p = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, timeout=120)
    if p.returncode:
        raise PinError("git %s failed: %s" % (args[0], p.stderr.decode("utf-8", "replace").strip()[:300]))
    return p.stdout


# Where release pins live (plan Part D.1, "both layouts"): an old pin left here after the change is outstanding.
PIN_PATHS = ("SKILLS.md", "skills", "demo-plugin", "plugin", "prompt-scripts", "references", "llms.txt")
# What the entry arm's answers depend on besides the skill text (plan Part C, late fixes).
ENTRY_EXTRA = ("evaluation/harness.py", "evaluation/clients.py", "evaluation/codex-isolated.toml",
               "evaluation/run.py", "evaluation/grade.py", "evaluation/cases", "evaluation/grading-prompt.md")


def changed(old, new):
    """[(status, old mode, new mode, path)] between two commits, renames reported as such."""
    out = git("diff", "--raw", "-z", "-M", old, new).split(b"\0")
    items, i = [], 0
    while i < len(out) and out[i]:
        meta = out[i].decode().lstrip(":").split()
        old_mode, new_mode, status = meta[0], meta[1], meta[4]
        if status[0] in "RC":
            items.append((status[0], old_mode, new_mode, out[i + 2].decode("utf-8")))
            i += 3
        else:
            items.append((status[0], old_mode, new_mode, out[i + 1].decode("utf-8")))
            i += 2
    return items


def version_pattern(version):
    v = re.escape(version.lstrip("v"))
    return r"(?<![\w.])v?%s(?![\w]|\.\d)" % v


def pin_contexts(version):
    """Where a version is a release pin: the required pins (below: links at the tag, release declarations, the
    checker's constants) and the checker's tests' {PIN}/v<version>/ links. Anywhere else (a working file's
    `Format: 0.2.0`, a `format_version` value, a CSV example row, or a claim such as "As of release 0.2.0
    the plugin has not been tested") it is ordinary text, so a pin-only change can't alter it."""
    v = re.escape(version.lstrip("v")) + r"(?![\w]|\.\d)"
    return required_pin_patterns(version) + [r"\{PIN\}/v?" + v + "/"]


def in_pin_layout(path):
    return any(path == p or path.startswith(p + "/") for p in PIN_PATHS)


def slots(text, old, new, also, in_layout=True):
    """Split text on release strings: (literal parts, release strings). A version counts only inside a pin
    context, and only in the pin layouts: elsewhere (docs/testing.md's record of the 0.2.0 decision, say) a
    release name is history, and changing it is not a pin move. An --also pair counts wherever it appears,
    since it is named explicitly."""
    hits = [m.span() for a in sorted({x for pair in also for x in pair}, key=len, reverse=True)
            for m in re.finditer(re.escape(a), text)]
    spans = [m.span() for ver in (old, new) for pat in pin_contexts(ver) for m in re.finditer(pat, text, re.M)] \
        if in_layout else []
    for m in re.finditer(version_pattern(old) + "|" + version_pattern(new), text):
        if any(a <= m.start() and m.end() <= b for a, b in spans):
            hits.append(m.span())
    literal, pins, at = [], [], 0
    for a, b in sorted(set(hits)):
        if a < at:
            continue                        # overlapping: the earlier match stands
        literal.append(text[at:a])
        pins.append(text[a:b])
        at = b
    literal.append(text[at:])
    return literal, pins


def pin_only(a, b, old, new, also, in_layout=True):
    """None if b is a with release strings moved from old to new (or left alone), else the first line that isn't."""
    la, sa = slots(a, old, new, also, in_layout)
    lb, sb = slots(b, old, new, also, in_layout)
    allowed = {o: n for o, n in also}

    def moved(x):
        if x in allowed:
            return allowed[x]
        return re.sub(re.escape(old.lstrip("v")) + "$", new.lstrip("v"), x)
    if la == lb and len(sa) == len(sb) and all(y == x or y == moved(x) for x, y in zip(sa, sb)):
        return None
    # Report the first line where b leaves the expected text: a with every release string moved forward.
    expected = "".join(part + (moved(sa[i]) if i < len(sa) else "") for i, part in enumerate(la))
    return first_difference(expected, b)


def first_difference(a, b):
    al, bl = a.split("\n"), b.split("\n")
    for n, (x, y) in enumerate(zip(al, bl), 1):
        if x != y:
            return n
    return min(len(al), len(bl)) + 1


def required_pin_patterns(old):
    """Required pins and current-release declarations (Part D.1: "links and release lines", the checker's
    constants and tests), in the forms skills/check_skills.py enforces:
    - a raw-content, blob or tree link to this repository at the old tag;
    - a JSON "version" field set to the old version;
    - a line that starts with "Release <old>" (a skill's release line, the skills README, llms.txt), and
      the statement that resource links are "pinned to release <old>";
    - the checker's RELEASE_LINE and PIN_REF constants.
    Prose that names an earlier release mid-line ("Release 0.1.0 was the first public release") is
    history, not a pin. Links the checker's tests build from PIN ({PIN}/v0.2.0/...) aren't matched: some
    are deliberate legacy fixtures, and the tests assert against PIN_REF, so a stale one fails them."""
    v = re.escape(old.lstrip("v")) + r"(?![\w]|\.\d)"
    repo = re.escape("CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/")
    return [r"raw\.githubusercontent\.com/" + repo + r"v?" + v + "/",
            r"github\.com/" + repo + r"(?:blob|tree)/v?" + v + "/",
            r'"version"\s*:\s*"v?' + v + '"',
            r"^[\s*_#>-]*Release v?" + v,
            r"pinned to release v?" + v,
            r'\b(?:RELEASE_LINE|PIN_REF)\s*=\s*"[^"]*?(?<![\w.])v?' + v]


def outstanding(ref, old):
    """[path:line] where a required pin to the old release remains in the pin layouts at ref."""
    args = ["git", "grep", "-n", "-I", "-P"]
    for pat in required_pin_patterns(old):
        args += ["-e", pat]
    p = subprocess.run(args + [ref, "--", *PIN_PATHS], cwd=ROOT, capture_output=True, timeout=120)
    if p.returncode not in (0, 1):
        raise PinError("git grep failed: %s" % p.stderr.decode("utf-8", "replace").strip()[:300])
    out = []
    for line in p.stdout.decode("utf-8", "replace").splitlines():
        _ref, path, number, _text = line.split(":", 3)
        out.append("%s:%s" % (path, number))
    return out


def pins(old, new, versions, also=()):
    """[(path, why)] for every change that isn't a pin, and every old pin left in the pin layouts."""
    v_old, v_new = versions
    problems = []
    for status, old_mode, new_mode, path in changed(old, new):
        if status != "M":
            problems.append((path, {"A": "added", "D": "deleted", "R": "renamed", "C": "copied", "T": "type changed"}
                             .get(status, status)))
            continue
        if old_mode != new_mode:
            problems.append((path, "mode changed from %s to %s" % (old_mode, new_mode)))
            continue
        if new_mode != "100644" and new_mode != "100755":
            problems.append((path, "not a regular file (mode %s)" % new_mode))
            continue
        a, b = git("show", "%s:%s" % (old, path)), git("show", "%s:%s" % (new, path))
        try:
            if b"\0" in a or b"\0" in b:
                raise UnicodeDecodeError("utf-8", b"", 0, 1, "NUL byte")
            ta, tb = a.decode("utf-8"), b.decode("utf-8")
        except UnicodeDecodeError:
            problems.append((path, "binary file changed"))
            continue
        line = pin_only(ta, tb, v_old, v_new, also, in_pin_layout(path))
        if line is not None:
            problems.append((path, "differs beyond moving release pins at line %d" % line))
    for where in outstanding(new, v_old):
        problems.append((where, "an old release pin is still here"))
    return problems


def skill_files(ref):
    """[(path, bytes)] of the hashed skill files at a commit, in harness.read_skills order."""
    names = git("ls-tree", "-r", "--name-only", ref, "--", "skills").decode("utf-8").split("\n")
    paths = ["SKILLS.md"] + sorted(n for n in names if re.fullmatch(r"skills/pqc-[^/]+/SKILL\.md", n))
    return [(p, git("show", "%s:%s" % (ref, p))) for p in paths]


def release_hash(ref):
    """The skill hash at a commit, computed as harness.read_skills computes it from the working tree."""
    h = hashlib.sha256()
    for _, data in skill_files(ref):
        h.update(data)
    return h.hexdigest()[:16]


def entry_inputs(old, new):
    """[path] of entry-arm inputs that differ between two commits: the entry skill files, and what builds and
    sends the prompt (harness, client settings, case files, the grading prompt)."""
    paths = sorted(p.relative_to(harness.ROOT).as_posix() for p in harness.ENTRY_SKILLS.values()) + list(ENTRY_EXTRA)
    out = git("diff", "--name-only", "-z", old, new, "--", *paths).decode("utf-8").split("\0")
    return sorted(x for x in out if x)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("pins")
    p.add_argument("old")
    p.add_argument("new")
    p.add_argument("--from", dest="from_version", required=True)
    p.add_argument("--to", dest="to_version", required=True)
    p.add_argument("--also", nargs=2, action="append", default=[], metavar=("OLD_TEXT", "NEW_TEXT"),
                   help="another release string pair to mask, such as a release date; printed with the result")
    e = sub.add_parser("entry")
    e.add_argument("old")
    e.add_argument("new")
    a = ap.parse_args(argv)
    try:
        if a.cmd == "pins":
            if a.from_version.lstrip("v") == a.to_version.lstrip("v"):
                raise PinError("--from and --to name the same version")
            problems = pins(a.old, a.new, (a.from_version, a.to_version), [tuple(x) for x in a.also])
            for old_text, new_text in a.also:
                print("also masked: %r -> %r" % (old_text, new_text))
            for path, why in problems:
                print("NOT A PIN: %s: %s" % (path, why))
            print("pin-only: %s; release hash at %s: %s" % ("yes" if not problems else "no", a.new, release_hash(a.new)))
            return 1 if problems else 0
        diff = entry_inputs(a.old, a.new)
        for path in diff:
            print("entry-arm input changed: %s" % path)
        print("entry-arm inputs byte-identical: %s" % ("yes" if not diff else "no"))
        return 1 if diff else 0
    except PinError as exc:
        print("pincheck: %s" % exc, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
