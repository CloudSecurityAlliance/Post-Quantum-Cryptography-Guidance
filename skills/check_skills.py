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
from urllib.parse import unquote

RELEASE_LINE = "Release 0.2.0 (December 2026)"
PIN_REF = "v0.2.0"
LEGACY_PIN_REF = "v0.1.0"
MARK_BEGIN = "<!-- shared-constraints:begin -->"
MARK_END = "<!-- shared-constraints:end -->"
STAGES = ("A", "B", "C", "release")
BUDGETS = {"shared": 590, "skill": 1675, "assess": 4100}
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
BUNDLED_DIRS = ("templates", "prompt-scripts", "references")

_REPO = re.escape("CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance")
_SEG = r"[^/\s)>\]\"'`]+"
RAW_PIN_RE = re.compile(
    r"https://raw\.githubusercontent\.com/" + _REPO + r"/(?P<ref>" + _SEG + r")/(?P<path>[^\s)>\]\"'`#]+)"
)
BLOB_RE = re.compile(r"https://github\.com/" + _REPO + r"/(?:blob|tree)/" + _SEG + r"/[^\s)>\]\"'`]*")
# Inline link: [text](dest "title"); dest may be <...> or contain one level of balanced parentheses.
INLINE_LINK_RE = re.compile(
    r"\[(?:[^\[\]]|\[[^\]]*\])*\]\(\s*(<[^>\n]*>|(?:[^()\s]|\([^()\s]*\))+)"
    r"(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^)]*\)))?\s*\)"
)
REF_DEF_RE = re.compile(r"^ {0,3}\[([^\]]+)\]:\s*(<[^>\n]*>|\S+)", re.MULTILINE)
REF_USE_RE = re.compile(r"\[([^\]]+)\]\[([^\]]*)\]")
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
PRE_RE = re.compile(r"<pre\b.*?</pre>", re.DOTALL | re.IGNORECASE)
LINK_OPEN_RE = re.compile(r"\]\(")
H2_RE = re.compile(r"^## +(.+?)\s*#*\s*$", re.MULTILINE)
HEADING_RE = re.compile(r"^#{1,6} +(.+?)\s*#*\s*$", re.MULTILINE)


def _unquote(value: str) -> str:
    """Decode a simple YAML string scalar: quoted, or plain with an optional trailing comment.

    Null and flow collections ([], {}) decode to an empty string, so they fail the description check.
    """
    value = value.strip()
    if value[:1] in ("\"", "'"):
        end = value.find(value[0], 1)
        return value[1:end] if end != -1 else value
    if value.startswith("#"):
        return ""
    value = re.split(r"\s+#", value, maxsplit=1)[0].strip()
    if value in ("null", "~", "Null", "NULL") or value.startswith(("[", "{")):
        return ""
    return value


def split_front_matter(text: str) -> tuple[dict[str, str], str]:
    """Parse simple `key: value` front matter between leading `---` lines (LF or CRLF); values may be quoted."""
    nl = "\r\n" if text.startswith("---\r\n") else "\n"
    if not text.startswith("---" + nl):
        return {}, text
    close = nl + "---" + nl
    end = text.find(close, 3 + len(nl))
    if end == -1:
        return {}, text
    meta = {}
    for line in text[3 + len(nl):end].splitlines():
        if ":" in line and line[:1] not in (" ", "\t", "#"):
            key, _, value = line.partition(":")
            meta[key.strip()] = _unquote(value)
    return meta, text[end + len(close):]


def plain_scalar_errors(text: str) -> list[str]:
    """Top-level `name`/`description` keys that break the one-line convention.

    Each must be a one-line value: no continuation lines (even after blank lines),
    no block style, and, unless quoted, no ':' followed by a space or tab and no trailing ':'.
    """
    nl = "\r\n" if text.startswith("---\r\n") else "\n"
    if not text.startswith("---" + nl):
        return []
    end = text.find(nl + "---" + nl, 3 + len(nl))
    if end == -1:
        return []
    bad: list[str] = []
    current = None  # the last name/description key seen, until the next top-level line
    for line in text[3 + len(nl):end].splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        if line[:1] in (" ", "\t"):
            if current and not line.lstrip().startswith("#") and current not in bad:
                bad.append(current)
            continue
        current = None
        m = re.match(r"(name|description)[ \t]*:(?:[ \t]+(.*))?$", line)
        if not m:
            continue
        current = m.group(1)
        raw = (m.group(2) or "").strip()
        if raw[:1] in ("\"", "'"):
            quoted = r'"(?:[^"\\]|\\.)*"' if raw[0] == '"' else r"'(?:[^']|'')*'"
            if not re.fullmatch(quoted + r"(?:[ \t]+#.*)?", raw):
                bad.append(current)
            continue
        value = re.split(r"[ \t]+#", raw, maxsplit=1)[0].strip()
        if value[:1] in ("|", ">"):
            bad.append(current)
        elif value and (re.search(r":[ \t]", value) or value.endswith(":")):
            bad.append(current)
    return bad


def shared_block(text: str) -> str | None:
    """Text between exactly one pair of standalone markers; None if missing, duplicated or empty."""
    lines = text.split("\n")
    begins = [i for i, line in enumerate(lines) if line.strip() == MARK_BEGIN]
    ends = [i for i, line in enumerate(lines) if line.strip() == MARK_END]
    if len(begins) != 1 or len(ends) != 1 or ends[0] <= begins[0]:
        return None
    content = "\n".join(lines[begins[0] + 1:ends[0]])
    return content if content.strip() else None


def word_count(text: str) -> int:
    """Whitespace-separated tokens of the body, front matter excluded."""
    return len(split_front_matter(text)[1].split())


def strip_fences(text: str) -> str:
    """Remove fenced code blocks per CommonMark: a fence closes only with the same character, at least as long."""
    out, fence = [], None
    for line in text.split("\n"):
        m = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if fence is None:
            if m and not (m.group(1)[0] == "`" and "`" in m.group(2)):
                fence = m.group(1)
                continue
            out.append(line)
        elif m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) and not m.group(2).strip():
            fence = None
    return "\n".join(out)


def strip_code(text: str) -> str:
    """Remove fenced code blocks, HTML comments and inline code spans."""
    return INLINE_CODE_RE.sub("", strip_fences(PRE_RE.sub("", COMMENT_RE.sub("", text))))


def has_release_line(text: str) -> bool:
    body = strip_code(split_front_matter(text)[1])
    return any(
        len(line.expandtabs(4)) - len(line.expandtabs(4).lstrip(" ")) < 4 and line.strip().strip("*_ ") == RELEASE_LINE
        for line in body.split("\n")
    )


def _slug(heading: str) -> str:
    """GitHub-style anchor for a heading."""
    s = re.sub(r"[`*]", "", heading.strip().lower())
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def _anchors(path: Path) -> set[str]:
    """GitHub-style anchors, keeping inline code text and adding -1, -2 suffixes for duplicates."""
    visible = strip_fences(PRE_RE.sub("", COMMENT_RE.sub("", _read(path))))
    seen: dict[str, int] = {}
    out = set()
    for h in HEADING_RE.findall(visible):
        base = _slug(h)
        n = seen.get(base, 0)
        out.add(base if n == 0 else f"{base}-{n}")
        seen[base] = n + 1
    return out


def _rel(root: Path, path: Path) -> str:
    return path.relative_to(root).as_posix()


def _read(path: Path) -> str:
    return path.read_bytes().decode("utf-8")


def _scanned_files(root: Path, layout: str) -> list[Path]:
    globs = ["skills/*/SKILL.md"] + [f"{d}/**/*.md" for d in BUNDLED_DIRS]
    if layout == "repo":
        globs += ["SKILLS.md", "skills/shared/*.md", "demo-plugin/skills/*/SKILL.md"]
    else:
        globs += ["shared/*.md"]
    return sorted({p for g in globs for p in root.glob(g) if p.is_file()})


def _relative_allowed(root: Path, f: Path, dest: Path) -> bool:
    """Relative links may point only into the bundled directories (or within them)."""
    rel = _rel(root, f)
    if rel in ("SKILLS.md", DEMO) or rel.startswith(("skills/shared/", "shared/")):
        return False
    top = _rel(root, dest).split("/", 1)[0]
    return top in BUNDLED_DIRS


def check_links(root: Path, files: list[Path], layout: str = "repo", legacy_pins_ok: bool = False) -> list[str]:
    """Rule 7: relative links resolve inside bundled directories; project pins use PIN_REF."""
    problems = []
    root_resolved = root.resolve()
    for f in files:
        rel = _rel(root, f)
        raw_text = _read(f)
        text = strip_code(raw_text)
        defs: dict[str, str] = {}
        for k, v in REF_DEF_RE.findall(text):
            defs.setdefault(k.strip().lower(), v)
        spans = [m.span() for m in INLINE_LINK_RE.finditer(text)]
        for m in LINK_OPEN_RE.finditer(text):
            if not any(a <= m.start() < b for a, b in spans):
                line_no = text.count("\n", 0, m.start()) + 1
                problems.append(f"{rel}: link on line {line_no} could not be parsed (use <...> for unusual destinations)")
        targets = INLINE_LINK_RE.findall(text) + list(defs.values())
        for text_part, ref in REF_USE_RE.findall(text):
            key = (ref or text_part).strip().lower()
            if key not in defs:
                problems.append(f"{rel}: reference-style link has no definition: [{ref or text_part}]")
        for target in targets:
            target = target[1:-1] if target.startswith("<") and target.endswith(">") else target
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            path_part, _, fragment = target.partition("#")
            path_part = unquote(path_part)
            dest = f if not path_part else (f.parent / path_part).resolve()
            if path_part:
                if not dest.is_relative_to(root_resolved) or not dest.exists():
                    problems.append(f"{rel}: relative link does not resolve: {target}")
                    continue
                if not _relative_allowed(root_resolved, f.resolve(), dest):
                    problems.append(f"{rel}: relative link leaves the bundled directories: {target}")
                    continue
            if fragment and dest.is_file() and dest.suffix == ".md" and fragment not in _anchors(dest):
                problems.append(f"{rel}: link fragment not found: {target}")
        for m in RAW_PIN_RE.finditer(text):
            ref = m.group("ref")
            path = unquote(m.group("path").rstrip(".,;:"))
            legacy_ok = legacy_pins_ok and rel in LEGACY and ref == LEGACY_PIN_REF
            if ref != PIN_REF and not legacy_ok:
                problems.append(f"{rel}: project link pinned to {ref}, expected {PIN_REF}: {path}")
            elif layout == "repo":
                target = (root / path).resolve()
                if not target.is_relative_to(root_resolved) or not target.is_file():
                    problems.append(f"{rel}: pinned path not in the source tree: {path}")
        for m in BLOB_RE.finditer(text):
            problems.append(f"{rel}: use a release-pinned raw URL, not a GitHub page link: {m.group(0)}")
    return problems


def _expected_files(expected: dict, layout: str, stage: str) -> list[str]:
    out = []
    for s in STAGES[: STAGES.index(stage) + 1]:
        out += expected.get(layout, {}).get(s, [])
    return out


def check(root: Path, layout: str = "repo", stage: str = "release", expected: dict | None = None) -> list[str]:
    """Return one problem per line; an empty list means pass."""
    if layout not in ("repo", "plugin"):
        raise ValueError(f"unknown layout: {layout}")
    if stage not in STAGES:
        raise ValueError(f"unknown stage: {stage}")
    if layout == "plugin" and stage != "release":
        raise ValueError("the plugin layout has only the release stage")
    root = Path(root)
    if not root.is_dir():
        return [f"{root}: root directory does not exist"]
    if expected is None:
        expected = json.loads(_read(Path(__file__).resolve().parent / "expected_files.json"))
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
        if not 1 <= len(meta.get("description", "").strip()) <= 1024:
            problems.append(f"{rel}: description must be 1-1,024 characters")
        for key in plain_scalar_errors(_read(f)):
            problems.append(f"{rel}: front matter {key!r} must be one line, with ': ' only inside quotes")

    # Rule 3: assess parity, byte for byte after front matter (repo layout).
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

    canonical_block = None
    if canonical_block_file.is_file():
        canonical_block = shared_block(_read(canonical_block_file))
        if canonical_block is None:
            problems.append(f"{_rel(root, canonical_block_file)}: needs exactly one non-empty shared-constraints block")
        elif len(canonical_block.split()) > BUDGETS["shared"]:
            problems.append(
                f"{_rel(root, canonical_block_file)}: shared block is {len(canonical_block.split())} words, "
                f"budget {BUDGETS['shared']}"
            )

    for f in carriers:
        rel = _rel(root, f)
        text = _read(f)
        # Rule 4: shared block identical.
        if canonical_block is not None and shared_block(split_front_matter(text)[1]) != canonical_block:
            problems.append(f"{rel}: shared block missing, duplicated or different from {_rel(root, canonical_block_file)}")
        # Rule 5: budgets.
        is_assess = rel in LEGACY or (layout == "plugin" and f.parent.name == "assess")
        budget = BUDGETS["assess"] if is_assess else BUDGETS["skill"]
        words = word_count(text)
        if words > budget:
            problems.append(f"{rel}: {words} words, budget {budget}")
        # Rule 6: release line on a line of its own.
        if not has_release_line(text):
            problems.append(f"{rel}: release line {RELEASE_LINE!r} missing from the body")

    # Rule 7: links.
    problems += check_links(root, _scanned_files(root, layout), layout=layout, legacy_pins_ok=stage_a)

    # Rule 8: prompt-script headings, outside code.
    for f in sorted(root.glob("prompt-scripts/*.md")):
        if f.name == "README.md":
            continue
        it = iter(H2_RE.findall(strip_code(_read(f))))
        if not all(any(h == want for h in it) for want in REQUIRED_HEADINGS):
            problems.append(f"{_rel(root, f)}: level-2 headings must include, in order: {', '.join(REQUIRED_HEADINGS)}")

    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--layout", choices=("repo", "plugin"), default="repo")
    parser.add_argument("--stage", choices=STAGES, default="release")
    parser.add_argument("root", nargs="?", default=".")
    args = parser.parse_args(argv)
    try:
        problems = check(Path(args.root), layout=args.layout, stage=args.stage)
    except ValueError as e:
        print(e)
        return 2
    for p in problems:
        print(p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
