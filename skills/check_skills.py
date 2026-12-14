"""Check the skills, templates, references and prompt scripts for release consistency.

Standard library only. Usage:
    python3 -I skills/check_skills.py [--layout repo|plugin] [--stage A|B|C|release] [root]

Prints one problem per line and exits 1 if there are any. The rules are listed in
docs/plans/2026-12-14-skills-and-plugin.md, Task 1.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

RELEASE_LINE = "Release 0.2.0 (December 2026)"
PIN_REF = "v0.2.0"
MARK_BEGIN = "<!-- shared-constraints:begin -->"
MARK_END = "<!-- shared-constraints:end -->"
STAGES = ("A", "B", "C", "release")
BUDGETS = {"shared": 550, "skill": 1600, "assess": 3950}
REQUIRED_HEADINGS = (
    "Purpose",
    "What it reads and must never do",
    "Inputs",
    "Steps",
    "Platform notes",
    "Output",
    "How to validate",
)
PACKAGED = "skills/post-quantum-cryptography-guidance/SKILL.md"
DEMO = "demo-plugin/skills/assess/SKILL.md"
LEGACY = ("SKILLS.md", PACKAGED, DEMO)

_REPO = "CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance"
_STOP = r"[^/\s)>\]\"'`]"
PIN_RE = re.compile(
    r"https://(?:raw\.githubusercontent\.com/" + re.escape(_REPO) + r"/(?P<ref1>" + _STOP + r"+)"
    r"|github\.com/" + re.escape(_REPO) + r"/(?:blob|tree)/(?P<ref2>" + _STOP + r"+))"
    r"/(?P<path>[^\s)>\]\"'`#]+)"
)
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
H2_RE = re.compile(r"^## +(.+?)\s*$", re.MULTILINE)


def split_front_matter(text: str) -> tuple[dict[str, str], str]:
    """Parse simple `key: value` front matter between leading `---` lines."""
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    meta = {}
    for line in text[4:end].splitlines():
        if ":" in line:
            key, _, value = line.partition(":")
            meta[key.strip()] = value.strip()
    return meta, text[end + 5:]


def shared_block(text: str) -> str | None:
    """Return the text between the shared-constraints markers, stripped, or None."""
    start = text.find(MARK_BEGIN)
    end = text.find(MARK_END)
    if start == -1 or end == -1 or end < start:
        return None
    return text[start + len(MARK_BEGIN):end].strip()


def word_count(text: str) -> int:
    """Whitespace-separated tokens of the body, front matter excluded."""
    return len(split_front_matter(text)[1].split())


def _rel(root: Path, path: Path) -> str:
    return path.relative_to(root).as_posix()


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _scanned_files(root: Path, layout: str) -> list[Path]:
    globs = ["skills/*/SKILL.md", "templates/**/*.md", "references/**/*.md", "prompt-scripts/**/*.md"]
    if layout == "repo":
        globs += ["SKILLS.md", "skills/shared/*.md", "demo-plugin/skills/*/SKILL.md"]
    else:
        globs += ["shared/*.md"]
    found = {p for g in globs for p in root.glob(g) if p.is_file()}
    return sorted(found)


def check_links(root: Path, files: list[Path], layout: str = "repo", legacy_pins_ok: bool = False) -> list[str]:
    """Rule 7: relative links resolve; project pins use PIN_REF and (repo layout) name existing paths."""
    problems = []
    root_resolved = root.resolve()
    for f in files:
        rel = _rel(root, f)
        text = _read(f)
        for target in LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = target.split("#", 1)[0]
            if not target:
                continue
            dest = (f.parent / target).resolve()
            if not dest.is_relative_to(root_resolved) or not dest.exists():
                problems.append(f"{rel}: relative link does not resolve: {target}")
        for m in PIN_RE.finditer(text):
            ref = m.group("ref1") or m.group("ref2")
            path = m.group("path").rstrip(".,;:")
            if ref != PIN_REF:
                if legacy_pins_ok and rel in LEGACY:
                    continue
                problems.append(f"{rel}: project link pinned to {ref}, expected {PIN_REF}: {path}")
            elif layout == "repo" and not (root / path).exists():
                problems.append(f"{rel}: pinned path not in the source tree: {path}")
    return problems


def _expected_files(expected: dict, layout: str, stage: str) -> list[str]:
    stages = STAGES[: STAGES.index(stage) + 1]
    out = []
    for s in stages:
        out += expected.get(layout, {}).get(s, [])
    return out


def check(root: Path, layout: str = "repo", stage: str = "release", expected: dict | None = None) -> list[str]:
    """Return one problem per line; an empty list means pass."""
    if layout not in ("repo", "plugin"):
        raise ValueError(f"unknown layout: {layout}")
    if stage not in STAGES:
        raise ValueError(f"unknown stage: {stage}")
    if expected is None:
        expected = json.loads(_read(Path(__file__).resolve().parent / "expected_files.json"))
    root = Path(root)
    problems: list[str] = []
    stage_a = stage == "A"

    # Rule 1: expected files.
    for rel in _expected_files(expected, layout, stage):
        if not (root / rel).is_file():
            problems.append(f"{rel}: expected file is missing")

    # Rule 2: front matter.
    skill_globs = ["skills/*/SKILL.md"] + (["demo-plugin/skills/*/SKILL.md"] if layout == "repo" else [])
    skill_files = sorted({p for g in skill_globs for p in root.glob(g) if p.is_file()})
    for f in skill_files:
        meta, _ = split_front_matter(_read(f))
        rel = _rel(root, f)
        if meta.get("name") != f.parent.name:
            problems.append(f"{rel}: front matter name {meta.get('name')!r} does not match directory {f.parent.name!r}")
        if not 1 <= len(meta.get("description", "")) <= 1024:
            problems.append(f"{rel}: description must be 1-1,024 characters")

    # Rule 3: assess parity (repo layout).
    if layout == "repo" and (root / "SKILLS.md").is_file():
        canonical = _read(root / "SKILLS.md")
        for rel in (PACKAGED, DEMO):
            p = root / rel
            if p.is_file() and split_front_matter(_read(p))[1] != canonical:
                problems.append(f"{rel}: body differs from SKILLS.md")

    # Which files carry the shared block, budget and release line.
    if layout == "repo":
        carriers = sorted(root.glob("skills/pqc-*/SKILL.md"))
        if not stage_a:
            carriers += [root / rel for rel in LEGACY if (root / rel).is_file()]
        canonical_block_file = root / "skills/shared/constraints.md"
    else:
        carriers = skill_files
        canonical_block_file = root / "shared/constraints.md"

    canonical_block = shared_block(_read(canonical_block_file)) if canonical_block_file.is_file() else None
    if canonical_block_file.is_file():
        if canonical_block is None:
            problems.append(f"{_rel(root, canonical_block_file)}: shared-constraints markers missing")
        elif len(canonical_block.split()) > BUDGETS["shared"]:
            problems.append(
                f"{_rel(root, canonical_block_file)}: shared block is {len(canonical_block.split())} words, "
                f"budget {BUDGETS['shared']}"
            )

    for f in carriers:
        rel = _rel(root, f)
        text = _read(f)
        # Rule 4: shared block identical.
        if canonical_block is not None and shared_block(text) != canonical_block:
            problems.append(f"{rel}: shared block missing or differs from {_rel(root, canonical_block_file)}")
        # Rule 5: budgets.
        is_assess = rel in LEGACY or (layout == "plugin" and f.parent.name == "assess")
        budget = BUDGETS["assess"] if is_assess else BUDGETS["skill"]
        words = word_count(text)
        if words > budget:
            problems.append(f"{rel}: {words} words, budget {budget}")
        # Rule 6: release line.
        if RELEASE_LINE not in text:
            problems.append(f"{rel}: release line {RELEASE_LINE!r} missing")

    # Rule 7: links.
    problems += check_links(root, _scanned_files(root, layout), layout=layout, legacy_pins_ok=stage_a)

    # Rule 8: prompt-script headings.
    for f in sorted(root.glob("prompt-scripts/*.md")):
        if f.name == "README.md":
            continue
        headings = H2_RE.findall(_read(f))
        it = iter(headings)
        if not all(any(h == want for h in it) for want in REQUIRED_HEADINGS):
            problems.append(f"{_rel(root, f)}: level-2 headings must include, in order: {', '.join(REQUIRED_HEADINGS)}")

    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--layout", choices=("repo", "plugin"), default="repo")
    parser.add_argument("--stage", choices=STAGES, default="release")
    parser.add_argument("root", nargs="?", default=".")
    args = parser.parse_args(argv)
    problems = check(Path(args.root), layout=args.layout, stage=args.stage)
    for p in problems:
        print(p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
