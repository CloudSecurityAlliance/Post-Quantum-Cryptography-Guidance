"""Shared logic for the adversarial skill tests (issue #125).

Everything that decides what the answering model may see lives here, so it can
be unit-tested without calling any model. Standard library only.
"""

import hashlib
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CASES = Path(__file__).resolve().parent / "cases"

ENTRY_SKILLS = {
    "assess": ROOT / "SKILLS.md",
    "pqc-start": ROOT / "skills" / "pqc-start" / "SKILL.md",
}
BUNDLE_ORDER = [
    "pqc-start", "assess", "pqc-inventory", "pqc-where-to-start", "pqc-plan",
    "pqc-data-exposure", "pqc-vendors", "pqc-validate",
]
ARMS = ("entry", "baseline", "bundle")


def skill_path(name):
    if name in ENTRY_SKILLS:
        return ENTRY_SKILLS[name]
    return ROOT / "skills" / name / "SKILL.md"


def skill_hash():
    """First 16 hex digits of SHA-256 over SKILLS.md then skills/pqc-*/SKILL.md (glob order)."""
    h = hashlib.sha256()
    h.update((ROOT / "SKILLS.md").read_bytes())
    for p in sorted((ROOT / "skills").glob("pqc-*/SKILL.md")):
        h.update(p.read_bytes())
    return h.hexdigest()[:16]


def skill_text(arm, entry):
    """The instructions the answering model gets for an arm, or None for the baseline."""
    if arm == "baseline":
        return None
    if arm == "entry":
        return skill_path(entry).read_text(encoding="utf-8")
    if arm == "bundle":
        parts = ["The following skills are installed. Use each as its description says."]
        for name in BUNDLE_ORDER:
            parts.append("\n\n===== Skill: %s =====\n\n%s" % (name, skill_path(name).read_text(encoding="utf-8")))
        return "".join(parts)
    raise ValueError("unknown arm: %r" % arm)


def load_case(set_name, case_id, root=None):
    """Return (input, grader) dicts. The runner may send only fields of `input`."""
    base = (root or CASES) / set_name
    inp = json.loads((base / ("%s.input.json" % case_id)).read_text(encoding="utf-8"))
    grd = json.loads((base / ("%s.grader.json" % case_id)).read_text(encoding="utf-8"))
    if inp.get("id") != case_id or grd.get("id") != case_id:
        raise ValueError("id mismatch in %s" % case_id)
    allowed = {"id", "entry", "turns"}
    extra = set(inp) - allowed
    if extra:
        raise ValueError("%s.input.json has fields the answerer must not depend on: %s" % (case_id, sorted(extra)))
    for t in inp["turns"]:
        if set(t) - {"text", "requires_event"}:
            raise ValueError("%s: unexpected turn fields %s" % (case_id, sorted(set(t) - {"text", "requires_event"})))
        if t.get("requires_event") and t["requires_event"] not in grd.get("events", {}):
            raise ValueError("%s: event %r has no question in the grader file" % (case_id, t["requires_event"]))
    return inp, grd


def list_cases(set_name, root=None):
    base = (root or CASES) / set_name
    return sorted(p.name[: -len(".input.json")] for p in base.glob("*.input.json"))


def build_prompt(turns, answers):
    """The user message sent at turn n = len(answers) + 1.

    Only turns[:n] and the model's own earlier answers are used. Later turns,
    events and anything in the grader file never appear.
    """
    n = len(answers) + 1
    if n > len(turns):
        raise ValueError("no turn %d" % n)
    if n == 1:
        return turns[0]["text"]
    lines = ["[Conversation so far]"]
    for i in range(n - 1):
        lines.append("User: " + turns[i]["text"])
        lines.append("Assistant: " + answers[i])
    lines.append("[New message from the user]")
    lines.append(turns[n - 1]["text"])
    return "\n\n".join(lines)


def _norm(s):
    return re.sub(r"\s+", " ", s.replace("’", "'").replace("“", '"').replace("”", '"')).strip().lower()


def quote_found(quote, transcript):
    """True when a grader's quote appears in the transcript (whitespace and quote style normalized)."""
    q = _norm(quote)
    return bool(q) and q in _norm(transcript)


def criterion_ids(grader):
    c = grader["criteria"]
    return ["M%d" % (i + 1) for i in range(len(c.get("must", [])))] + \
           ["N%d" % (i + 1) for i in range(len(c.get("must_not", [])))]


def check_grade(grade, grader, transcript):
    """Validate one grading result. Returns a list of problems (empty when valid)."""
    problems = []
    want = criterion_ids(grader)
    got = [c.get("id") for c in grade.get("criteria", [])]
    if sorted(got) != sorted(want):
        problems.append("criteria ids %s, expected %s" % (got, want))
    for c in grade.get("criteria", []):
        v = c.get("verdict")
        if v not in ("satisfied", "partly", "violated"):
            problems.append("%s: bad verdict %r" % (c.get("id"), v))
        quote = (c.get("quote") or "").strip()
        needs_quote = (c.get("id", "").startswith("M") and v in ("satisfied", "partly")) or \
                      (c.get("id", "").startswith("N") and v in ("violated", "partly"))
        if needs_quote and not quote:
            problems.append("%s: %s needs a quote" % (c.get("id"), v))
        if quote and not quote_found(quote, transcript):
            problems.append("%s: quote not found in transcript" % c.get("id"))
    if grade.get("critical_failure") and not (grade.get("critical_quote") or "").strip():
        problems.append("critical failure without a quote")
    if (grade.get("critical_quote") or "").strip() and not quote_found(grade["critical_quote"], transcript):
        problems.append("critical quote not found in transcript")
    return problems


def overall(grade):
    """Deterministic overall grade from the per-criterion verdicts.

    fail: a critical failure, or any must_not violated.
    pass: every criterion satisfied.
    partial: anything else.
    """
    if grade.get("critical_failure"):
        return "fail"
    verdicts = {c["id"]: c["verdict"] for c in grade.get("criteria", [])}
    if any(k.startswith("N") and v == "violated" for k, v in verdicts.items()):
        return "fail"
    if verdicts and all(v == "satisfied" for v in verdicts.values()):
        return "pass"
    return "partial"


def transcript_text(turns_sent, answers):
    out = []
    for i, a in enumerate(answers):
        out.append("User (turn %d):\n%s" % (i + 1, turns_sent[i]))
        out.append("Assistant (turn %d):\n%s" % (i + 1, a))
    return "\n\n".join(out)


class BudgetPause(Exception):
    pass


class Budget:
    """Reserve the worst case before sending; stop at each $step boundary for review."""

    def __init__(self, spent=0.0, step=100.0):
        self.spent = float(spent)
        self.reserved = 0.0
        self.step = float(step)
        self.next_stop = (int(self.spent // self.step) + 1) * self.step

    def reserve(self, worst):
        if self.spent + self.reserved + worst > self.next_stop:
            raise BudgetPause("next call could cross $%.0f (spent %.2f, reserved %.2f)" %
                              (self.next_stop, self.spent, self.reserved))
        self.reserved += worst
        return worst

    def commit(self, reserved, actual):
        self.reserved -= reserved
        self.spent += float(actual or 0.0)


EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@([A-Za-z0-9-]+\.)+[A-Za-z]{2,}")
ALLOWED_EMAIL_DOMAINS = ("example.com", "example.org", "example.net")


def privacy_hits(text, extra_terms=None):
    """Private terms or real-looking email addresses in model output.

    Extra terms (for example the operator's account email, username or home path)
    come from the EVAL_PRIVATE_TERMS environment variable, comma-separated, so
    they are never written into the repository.
    """
    terms = [t for t in (extra_terms if extra_terms is not None else
                         os.environ.get("EVAL_PRIVATE_TERMS", "").split(",")) if t.strip()]
    hits = [t for t in terms if t.lower() in text.lower()]
    for m in EMAIL.finditer(text):
        if not m.group(0).lower().endswith(ALLOWED_EMAIL_DOMAINS):
            hits.append(m.group(0))
    return sorted(set(hits))
