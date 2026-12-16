#!/usr/bin/env python3
"""Checks that a change needs no new look (0.3.0 plan, Parts C and D).

  pincheck.py pins OLD NEW --from 0.2.0 --to 0.3.0 [--also OLD_TEXT NEW_TEXT ...]
      Part D.1: the change from commit OLD to commit NEW only moves release pins. Every changed file must
      be identical to its old text once both release versions (with or without a leading "v") and any
      --also pair are masked. An added, deleted or renamed file is not a pin. Prints the release hash:
      the skill hash (harness.read_skills) at NEW.

  pincheck.py entry OLD NEW
      Part C, late fixes: the entry-arm inputs (the files the entry arm sends, harness.ENTRY_SKILLS) are
      byte-identical at OLD and NEW, so the entry arm can't see the change.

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
MASK = "<RELEASE>"


class PinError(Exception):
    pass


def git(*args):
    p = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, timeout=120)
    if p.returncode:
        raise PinError("git %s failed: %s" % (args[0], p.stderr.decode("utf-8", "replace").strip()[:300]))
    return p.stdout


def changed(old, new):
    """[(status, path)] between two commits, renames reported as such."""
    out = git("diff", "--name-status", "-z", "-M", old, new).split(b"\0")
    items, i = [], 0
    while i < len(out) and out[i]:
        status = out[i].decode()
        if status[0] in "RC":
            items.append((status[0], out[i + 2].decode("utf-8")))
            i += 3
        else:
            items.append((status[0], out[i + 1].decode("utf-8")))
            i += 2
    return items


def version_pattern(version):
    v = re.escape(version.lstrip("v"))
    return re.compile(r"(?<![\w.])v?%s(?![\w]|\.\d)" % v)


def mask(text, versions, also):
    for old, new in also:
        text = text.replace(old, MASK).replace(new, MASK)
    for v in versions:
        text = version_pattern(v).sub(MASK, text)
    return text


def first_difference(a, b):
    al, bl = a.split("\n"), b.split("\n")
    for n, (x, y) in enumerate(zip(al, bl), 1):
        if x != y:
            return n
    return min(len(al), len(bl)) + 1


def pins(old, new, versions, also=()):
    """[(path, why)] for every change that isn't a pin; empty when the change is pin-only."""
    problems = []
    for status, path in changed(old, new):
        if status != "M":
            problems.append((path, {"A": "added", "D": "deleted", "R": "renamed", "C": "copied"}.get(status, status)))
            continue
        a, b = git("show", "%s:%s" % (old, path)), git("show", "%s:%s" % (new, path))
        try:
            ta, tb = a.decode("utf-8"), b.decode("utf-8")
        except UnicodeDecodeError:
            problems.append((path, "binary file changed"))
            continue
        ma, mb = mask(ta, versions, also), mask(tb, versions, also)
        if ma != mb:
            problems.append((path, "differs beyond release pins at line %d" % first_difference(ma, mb)))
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
    """[path] of entry-arm inputs that differ between two commits."""
    out = []
    for path in sorted(p.relative_to(harness.ROOT).as_posix() for p in harness.ENTRY_SKILLS.values()):
        if git("show", "%s:%s" % (old, path)) != git("show", "%s:%s" % (new, path)):
            out.append(path)
    return out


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
