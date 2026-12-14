"""Tests for check_skills.py. Run: python3 -I -m unittest discover -s skills -p 'test_*.py' -v"""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import check_skills as cs  # noqa: E402

PIN = "https://raw.githubusercontent.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance"
SHARED = f"{cs.MARK_BEGIN}\nNo data leaves. Read only what you are pointed to.\n{cs.MARK_END}\n"
LEGACY_A = f"# Assess\n\nSee [the guide]({PIN}/v0.1.0/docs/guide.md).\n"
LEGACY_B = f"# Assess\n\n{cs.RELEASE_LINE}\n\n{SHARED}\nSee [the guide]({PIN}/v0.2.0/templates/README.md).\n"
PACKAGED = "skills/post-quantum-cryptography-guidance/SKILL.md"

EXPECTED = {
    "repo": {
        "A": ["skills/shared/constraints.md", "templates/README.md", "SKILLS.md", PACKAGED],
        "B": ["skills/pqc-start/SKILL.md"],
        "C": ["skills/pqc-vendors/SKILL.md"],
        "release": [],
    },
    "plugin": {"release": ["skills/start/SKILL.md", "shared/constraints.md"]},
}


def front(name, desc="Use when testing the checker."):
    return f"---\nname: {name}\ndescription: {desc}\n---\n"


def skill(name, extra=""):
    return front(name) + f"# {name}\n\n{cs.RELEASE_LINE}\n\n{SHARED}\n{extra}"


def write(root, files):
    for rel, text in files.items():
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")


def tree_a():
    return {
        "skills/shared/constraints.md": SHARED,
        "templates/README.md": "# Templates\n",
        "SKILLS.md": LEGACY_A,
        PACKAGED: front("post-quantum-cryptography-guidance") + LEGACY_A,
    }


def tree_b():
    t = tree_a()
    t["SKILLS.md"] = LEGACY_B
    t[PACKAGED] = front("post-quantum-cryptography-guidance") + LEGACY_B
    t["skills/pqc-start/SKILL.md"] = skill("pqc-start")
    return t


def tree_c():
    t = tree_b()
    t["skills/pqc-vendors/SKILL.md"] = skill("pqc-vendors")
    return t


def tree_plugin(extra=""):
    return {
        "shared/constraints.md": SHARED,
        "templates/README.md": "# Templates\n",
        "skills/start/SKILL.md": skill("start", extra),
    }


class CheckerTestCase(unittest.TestCase):
    def run_check(self, files, stage="C", layout="repo", mutate=None):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write(root, files)
            if mutate:
                mutate(root)
            return cs.check(root, layout=layout, stage=stage, expected=EXPECTED)

    def assertOneProblemNaming(self, problems, rel):
        self.assertEqual(len(problems), 1, problems)
        self.assertIn(rel, problems[0])


class TestStages(CheckerTestCase):
    def test_stage_trees(self):
        self.assertEqual(self.run_check(tree_a(), stage="A"), [])
        self.assertNotEqual(self.run_check(tree_a(), stage="B"), [])
        self.assertEqual(self.run_check(tree_b(), stage="B"), [])
        self.assertNotEqual(self.run_check(tree_b(), stage="C"), [])
        self.assertEqual(self.run_check(tree_c(), stage="C"), [])

    def test_legacy_assess_stage_a(self):
        repo = Path(__file__).resolve().parent.parent
        r = subprocess.run(
            ["git", "-C", str(repo), "show", "v0.1.0:SKILLS.md"],
            capture_output=True, text=True, check=False,
        )
        if r.returncode != 0:
            self.skipTest("tag v0.1.0 not available in this checkout")
        body = r.stdout
        t = tree_a()
        t["SKILLS.md"] = body
        t[PACKAGED] = front("post-quantum-cryptography-guidance") + body
        self.assertEqual(self.run_check(t, stage="A"), [])
        t["skills/pqc-start/SKILL.md"] = skill("pqc-start")
        self.assertNotEqual(self.run_check(t, stage="B"), [])


class TestRules(CheckerTestCase):
    def test_expected_files_missing_skill(self):
        t = tree_c()
        del t["skills/pqc-vendors/SKILL.md"]
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-vendors/SKILL.md")

    def test_front_matter_name_matches_dir(self):
        t = tree_c()
        t["skills/pqc-start/SKILL.md"] = skill("start")
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-start/SKILL.md")
        t = tree_c()
        t["skills/pqc-start/SKILL.md"] = t["skills/pqc-start/SKILL.md"].replace(
            "description: Use when testing the checker.", "description:"
        )
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-start/SKILL.md")

    def test_assess_copies_identical(self):
        t = tree_c()
        t[PACKAGED] = t[PACKAGED] + "Extra line.\n"
        self.assertOneProblemNaming(self.run_check(t), PACKAGED)
        t = tree_c()
        t["demo-plugin/skills/assess/SKILL.md"] = front("assess") + LEGACY_B + "Drift.\n"
        self.assertOneProblemNaming(self.run_check(t), "demo-plugin/skills/assess/SKILL.md")

    def test_shared_block_identical(self):
        t = tree_c()
        t["skills/pqc-start/SKILL.md"] = t["skills/pqc-start/SKILL.md"].replace(
            "No data leaves.", "Data may leave."
        )
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-start/SKILL.md")

    def test_word_budget(self):
        t = tree_c()
        t["skills/pqc-start/SKILL.md"] = skill("pqc-start", "word " * cs.BUDGETS["skill"])
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-start/SKILL.md")
        t = tree_c()
        big = f"{cs.MARK_BEGIN}\n{'word ' * (cs.BUDGETS['shared'] + 1)}\n{cs.MARK_END}\n"
        for rel in list(t):
            t[rel] = t[rel].replace(SHARED, big)
        self.assertOneProblemNaming(self.run_check(t), "skills/shared/constraints.md")

    def test_release_line_identical(self):
        t = tree_c()
        t["skills/pqc-vendors/SKILL.md"] = t["skills/pqc-vendors/SKILL.md"].replace(
            cs.RELEASE_LINE, "Release 0.1.0 (December 2026)"
        )
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-vendors/SKILL.md")

    def test_relative_links_resolve(self):
        ok = "[t](../../templates/README.md) [a](#anchor) [u](https://example.org/x)"
        t = tree_c()
        t["skills/pqc-start/SKILL.md"] = skill("pqc-start", ok)
        self.assertEqual(self.run_check(t), [])
        t["skills/pqc-start/SKILL.md"] = skill("pqc-start", "[t](../../templates/missing.md)")
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-start/SKILL.md")

    def test_pinned_url_path_exists(self):
        t = tree_c()
        t["skills/pqc-start/SKILL.md"] = skill("pqc-start", f"[r]({PIN}/v0.2.0/templates/README.md)")
        self.assertEqual(self.run_check(t), [])
        t["skills/pqc-start/SKILL.md"] = skill("pqc-start", f"[r]({PIN}/v0.2.0/docs/nope.md)")
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-start/SKILL.md")

    def test_stale_pin_rejected(self):
        t = tree_c()
        t["skills/pqc-start/SKILL.md"] = skill("pqc-start", f"[r]({PIN}/v0.1.0/templates/README.md)")
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-start/SKILL.md")
        t = tree_c()
        t["SKILLS.md"] = LEGACY_B + f"[r]({PIN}/v0.1.0/templates/README.md)\n"
        t[PACKAGED] = front("post-quantum-cryptography-guidance") + t["SKILLS.md"]
        self.assertTrue(any("SKILLS.md" in p for p in self.run_check(t)))

    def test_upstream_link_ignored(self):
        t = tree_c()
        t["skills/pqc-start/SKILL.md"] = skill(
            "pqc-start", "[s_client](https://docs.openssl.org/3.5/man1/openssl-s_client/)"
        )
        self.assertEqual(self.run_check(t), [])

    def test_prompt_script_headings(self):
        good = "".join(f"## {h}\n\nText.\n\n" for h in cs.REQUIRED_HEADINGS)
        t = tree_c()
        t["prompt-scripts/check.md"] = "# Check\n\n" + good
        self.assertEqual(self.run_check(t), [])
        t["prompt-scripts/check.md"] = "# Check\n\n" + good.replace("## Platform notes", "## Notes")
        self.assertOneProblemNaming(self.run_check(t), "prompt-scripts/check.md")

    def test_prompt_script_readme_exempt(self):
        t = tree_c()
        t["prompt-scripts/README.md"] = "# Prompt scripts\n\nNo required headings here.\n"
        self.assertEqual(self.run_check(t), [])

    def test_plugin_layout_links(self):
        ok = tree_plugin("[t](../../templates/README.md)")
        self.assertEqual(self.run_check(ok, stage="release", layout="plugin"), [])
        bad = tree_plugin("[t](../../templates/missing.md)")
        self.assertOneProblemNaming(
            self.run_check(bad, stage="release", layout="plugin"), "skills/start/SKILL.md"
        )


class TestHelpers(unittest.TestCase):
    def test_split_front_matter(self):
        meta, body = cs.split_front_matter("---\nname: x\ndescription: y: z\n---\n# Body\n")
        self.assertEqual(meta, {"name": "x", "description": "y: z"})
        self.assertEqual(body, "# Body\n")
        self.assertEqual(cs.split_front_matter("# No front\n"), ({}, "# No front\n"))

    def test_shared_block_and_word_count(self):
        self.assertEqual(cs.shared_block("a\n" + SHARED), "No data leaves. Read only what you are pointed to.")
        self.assertIsNone(cs.shared_block("no markers"))
        self.assertEqual(cs.word_count("---\nname: x\n---\none two  three\n"), 3)


if __name__ == "__main__":
    unittest.main()
