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
        "docs/guide.md": "# Guide\n",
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
        for m in cs.RAW_PIN_RE.finditer(body):
            t.setdefault(m.group("path").rstrip(".,;:"), "# placeholder\n")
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
        ok = "## Anchor\n\n[t](../../templates/README.md) [a](#anchor) [u](https://example.org/x)"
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


class TestHardening(CheckerTestCase):
    def test_crlf_drift_in_packaged_copy(self):
        t = tree_c()
        t[PACKAGED] = front("post-quantum-cryptography-guidance") + LEGACY_B.replace("\n", "\r\n")
        self.assertTrue(any(PACKAGED in p for p in self.run_check(t)))

    def test_duplicate_or_empty_block(self):
        t = tree_c()
        t["skills/pqc-start/SKILL.md"] = skill("pqc-start", SHARED)
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-start/SKILL.md")
        self.assertIsNone(cs.shared_block(f"{cs.MARK_BEGIN}\n\n{cs.MARK_END}\n"))
        self.assertIsNone(cs.shared_block(f"text {cs.MARK_BEGIN} inline\nx\n{cs.MARK_END}\n"))

    def test_release_line_must_stand_alone(self):
        t = tree_c()
        body = skill("pqc-vendors").replace(f"{cs.RELEASE_LINE}\n", f"See {cs.RELEASE_LINE} notes.\n")
        t["skills/pqc-vendors/SKILL.md"] = body
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-vendors/SKILL.md")
        t["skills/pqc-vendors/SKILL.md"] = skill("pqc-vendors").replace(
            f"{cs.RELEASE_LINE}\n", f"*{cs.RELEASE_LINE}*\n"
        )
        self.assertEqual(self.run_check(t), [])
        fm_only = front("pqc-vendors").replace("---\n", f"---\nrelease: {cs.RELEASE_LINE}\n", 1)
        t["skills/pqc-vendors/SKILL.md"] = fm_only + f"# x\n\n{SHARED}\n"
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-vendors/SKILL.md")

    def test_fenced_or_reordered_headings_fail(self):
        good = "".join(f"## {h}\n\nText.\n\n" for h in cs.REQUIRED_HEADINGS)
        t = tree_c()
        t["prompt-scripts/check.md"] = "# Check\n\n```\n" + good + "```\n"
        self.assertOneProblemNaming(self.run_check(t), "prompt-scripts/check.md")
        rev = "".join(f"## {h}\n\nText.\n\n" for h in reversed(cs.REQUIRED_HEADINGS))
        t["prompt-scripts/check.md"] = "# Check\n\n" + rev
        self.assertOneProblemNaming(self.run_check(t), "prompt-scripts/check.md")

    def test_link_forms(self):
        t = tree_c()
        t["templates/file (draft).md"] = "# Draft\n"
        t["templates/paren(x).md"] = "# Paren\n\n## `code` heading\n\n## Dup\n\n## Dup\n"
        t["skills/pqc-start/SKILL.md"] = skill(
            "pqc-start",
            "[a](<../../templates/README.md>) [b](<../../templates/file (draft).md>) "
            "[p](../../templates/paren(x).md) [q](../../templates/%52EADME.md) "
            "[c](../../templates/README.md 'title') `[d](../../templates/nope.md)`\n"
            "```\n[e](../../templates/nope.md)\n```\n",
        )
        self.assertEqual(self.run_check(t), [])
        for bad in (
            "[x](../../templates/nope.md 'title')",
            "[x][missing]",
            "[x](../../templates/README.md#no-such-heading)",
            "[x](../../templates/missing(a(b)).md)",
            "[x](../../templates/paren(x).md#nope)",
        ):
            t["skills/pqc-start/SKILL.md"] = skill("pqc-start", bad)
            self.assertOneProblemNaming(self.run_check(t), "skills/pqc-start/SKILL.md")

    def test_reference_definition_checked(self):
        t = tree_c()
        t["skills/pqc-start/SKILL.md"] = skill("pqc-start", "[x][tpl]\n\n[tpl]: ../../templates/nope.md\n")
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-start/SKILL.md")

    def test_relative_link_must_stay_in_bundled_dirs(self):
        t = tree_c()
        t["docs/guide.md"] = "# Guide\n"
        t["skills/pqc-start/SKILL.md"] = skill("pqc-start", "[g](../../docs/guide.md)")
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-start/SKILL.md")

    def test_legacy_exception_only_for_v010_at_stage_a(self):
        t = tree_a()
        t["SKILLS.md"] = LEGACY_A + f"[m]({PIN}/main/missing.md) [n]({PIN}/v0.1.0/made-up-file.md)\n"
        t[PACKAGED] = front("post-quantum-cryptography-guidance") + t["SKILLS.md"]
        problems = self.run_check(t, stage="A")
        self.assertTrue(problems and all("main" in p or "made-up-file" in p for p in problems), problems)
        self.assertTrue(any("made-up-file" in p for p in problems), problems)

    def test_pin_traversal_and_blob_links_fail(self):
        t = tree_c()
        t["skills/pqc-start/SKILL.md"] = skill("pqc-start", f"[r]({PIN}/v0.2.0/../../etc/hosts)")
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-start/SKILL.md")
        blob = "https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/v0.2.0/templates/README.md"
        t["skills/pqc-start/SKILL.md"] = skill("pqc-start", f"[b]({blob})")
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-start/SKILL.md")

    def test_quoted_empty_description_fails(self):
        t = tree_c()
        t["skills/pqc-start/SKILL.md"] = skill("pqc-start").replace(
            "description: Use when testing the checker.", 'description: ""'
        )
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-start/SKILL.md")
        t["skills/pqc-start/SKILL.md"] = skill("pqc-start").replace("name: pqc-start", 'name: "pqc-start"')
        self.assertEqual(self.run_check(t), [])

    def test_budget_boundaries(self):
        t = tree_c()
        base = cs.word_count(skill("pqc-start"))
        t["skills/pqc-start/SKILL.md"] = skill("pqc-start", "w " * (cs.BUDGETS["skill"] - base))
        self.assertEqual(self.run_check(t), [])
        t["skills/pqc-start/SKILL.md"] = skill("pqc-start", "w " * (cs.BUDGETS["skill"] - base + 1))
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-start/SKILL.md")
        t = tree_c()
        t["SKILLS.md"] = LEGACY_B + "w " * cs.BUDGETS["assess"]
        t[PACKAGED] = front("post-quantum-cryptography-guidance") + t["SKILLS.md"]
        problems = self.run_check(t)
        self.assertTrue(any("SKILLS.md" in p and "budget" in p for p in problems), problems)

    def test_plugin_only_release_and_missing_root(self):
        with self.assertRaises(ValueError):
            cs.check(Path("."), layout="plugin", stage="A", expected=EXPECTED)
        self.assertTrue(cs.check(Path("/nonexistent-root-for-test"), expected=EXPECTED))

    def test_shipped_manifest_boundaries(self):
        shipped = cs.json.loads((Path(cs.__file__).parent / "expected_files.json").read_text())
        files = {}
        for rel in cs._expected_files(shipped, "repo", "C"):
            if rel.startswith("skills/pqc-"):
                files[rel] = skill(rel.split("/")[1])
            elif rel in (PACKAGED, "demo-plugin/skills/assess/SKILL.md"):
                name = "assess" if rel.startswith("demo") else "post-quantum-cryptography-guidance"
                files[rel] = front(name) + LEGACY_B
            elif rel == "SKILLS.md":
                files[rel] = LEGACY_B
            elif rel == "skills/shared/constraints.md":
                files[rel] = SHARED
            elif rel.startswith("prompt-scripts/") and not rel.endswith("README.md"):
                files[rel] = "# P\n\n" + "".join(f"## {h}\n\nText.\n\n" for h in cs.REQUIRED_HEADINGS)
            else:
                files[rel] = "# File\n"
        files["templates/README.md"] = "# Templates\n"
        self.assertEqual(self.run_check_with(files, "C", shipped), [])
        release_only = set(shipped["repo"]["release"])
        problems = self.run_check_with(files, "release", shipped)
        self.assertEqual({p.split(":")[0] for p in problems}, release_only)
        del files["demo-plugin/skills/assess/SKILL.md"]
        self.assertTrue(any("demo-plugin" in p for p in self.run_check_with(files, "C", shipped)))

    def run_check_with(self, files, stage, expected):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write(root, files)
            return cs.check(root, stage=stage, expected=expected)


class TestRound2(CheckerTestCase):
    def test_comments_hide_release_line_and_headings(self):
        t = tree_c()
        t["skills/pqc-vendors/SKILL.md"] = skill("pqc-vendors").replace(
            f"{cs.RELEASE_LINE}\n", f"<!--\n{cs.RELEASE_LINE}\n-->\n"
        )
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-vendors/SKILL.md")
        good = "".join(f"## {h}\n\nText.\n\n" for h in cs.REQUIRED_HEADINGS)
        t = tree_c()
        t["prompt-scripts/check.md"] = "# Check\n\n<!--\n" + good + "-->\n"
        self.assertOneProblemNaming(self.run_check(t), "prompt-scripts/check.md")

    def test_heading_anchor_forms(self):
        t = tree_c()
        t["templates/paren(x).md"] = "# Paren\n\n## `code` heading\n\n## Dup\n\n## Dup\n"
        t["skills/pqc-start/SKILL.md"] = skill(
            "pqc-start",
            "[a](../../templates/paren(x).md#code-heading) [b](../../templates/paren(x).md#dup-1)",
        )
        self.assertEqual(self.run_check(t), [])

    def test_crlf_front_matter_parses(self):
        meta, body = cs.split_front_matter("---\r\nname: x\r\ndescription: y\r\n---\r\n# B\r\n")
        self.assertEqual(meta, {"name": "x", "description": "y"})
        self.assertEqual(body, "# B\r\n")


class TestRound3(CheckerTestCase):
    def test_longer_fence_hides_release_line_and_headings(self):
        heads = "".join(f"## {h}\n\nText.\n\n" for h in cs.REQUIRED_HEADINGS)
        t = tree_c()
        t["skills/pqc-vendors/SKILL.md"] = skill("pqc-vendors").replace(
            f"{cs.RELEASE_LINE}\n", f"~~~~\n~~~\n{cs.RELEASE_LINE}\n~~~~\n"
        )
        t["prompt-scripts/check.md"] = "# Check\n\n~~~~\n~~~\n" + heads + "~~~~\n"
        problems = self.run_check(t)
        self.assertEqual(len(problems), 2, problems)

    def test_indented_release_line_fails(self):
        t = tree_c()
        t["skills/pqc-vendors/SKILL.md"] = skill("pqc-vendors").replace(
            f"{cs.RELEASE_LINE}\n", f"\n    {cs.RELEASE_LINE}\n"
        )
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-vendors/SKILL.md")

    def test_first_reference_definition_wins(self):
        t = tree_c()
        t["skills/pqc-start/SKILL.md"] = skill(
            "pqc-start", "[x][tpl]\n\n[tpl]: ../../templates/nope.md\n[tpl]: ../../templates/README.md\n"
        )
        problems = self.run_check(t)
        self.assertTrue(any("nope.md" in p for p in problems), problems)

    def test_yaml_comment_description(self):
        t = tree_c()
        t["skills/pqc-start/SKILL.md"] = skill("pqc-start").replace(
            "description: Use when testing the checker.", "description: # pending"
        )
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-start/SKILL.md")
        t["skills/pqc-start/SKILL.md"] = skill("pqc-start").replace(
            "description: Use when testing the checker.", 'description: "Use for issue #12 questions."'
        )
        self.assertEqual(self.run_check(t), [])

    def test_percent_encoded_pin_resolves(self):
        t = tree_c()
        t["templates/my file.md"] = "# Mine\n"
        t["skills/pqc-start/SKILL.md"] = skill("pqc-start", f"[r]({PIN}/v0.2.0/templates/my%20file.md)")
        self.assertEqual(self.run_check(t), [])


class TestRound4(CheckerTestCase):
    def test_tab_pre_and_comment_ordering(self):
        t = tree_c()
        t["skills/pqc-vendors/SKILL.md"] = skill("pqc-vendors").replace(f"{cs.RELEASE_LINE}\n", f"\t{cs.RELEASE_LINE}\n")
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-vendors/SKILL.md")
        t = tree_c()
        t["skills/pqc-vendors/SKILL.md"] = skill("pqc-vendors").replace(f"{cs.RELEASE_LINE}\n", f"<pre>\n{cs.RELEASE_LINE}\n</pre>\n")
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-vendors/SKILL.md")
        t = tree_c()
        t["skills/pqc-start/SKILL.md"] = skill("pqc-start", "<!-- ~~~ -->\n[x](../../templates/nope.md)\n")
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-start/SKILL.md")

    def test_underscore_anchor(self):
        t = tree_c()
        t["templates/README.md"] = "# Templates\n\n## service_id\n"
        t["skills/pqc-start/SKILL.md"] = skill("pqc-start", "[a](../../templates/README.md#service_id)")
        self.assertEqual(self.run_check(t), [])
        t["skills/pqc-start/SKILL.md"] = skill("pqc-start", "[a](../../templates/README.md#serviceid)")
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-start/SKILL.md")

    def test_empty_or_null_descriptions(self):
        for bad in ('"" # pending', "null", "[]"):
            t = tree_c()
            t["skills/pqc-start/SKILL.md"] = skill("pqc-start").replace(
                "description: Use when testing the checker.", f"description: {bad}"
            )
            self.assertOneProblemNaming(self.run_check(t), "skills/pqc-start/SKILL.md")


class TestRoundC(CheckerTestCase):
    def test_unquoted_colon_space_in_description(self):
        t = tree_c()
        t["skills/pqc-start/SKILL.md"] = skill("pqc-start").replace(
            "description: Use when testing the checker.", "description: Use when checked: returns findings."
        )
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-start/SKILL.md")
        t["skills/pqc-start/SKILL.md"] = skill("pqc-start").replace(
            "description: Use when testing the checker.", 'description: "Use when checked: returns findings."'
        )
        self.assertEqual(self.run_check(t), [])

    def test_colon_rule_cases(self):
        def fm(lines):
            return "---\n" + "\n".join(lines) + "\n---\nbody\n"
        bad = ["description"]
        for lines, want in [
            (["name: x", "description: a:\tb"], bad),
            (["name: x", "description: ends with:"], bad),
            (["name: x", "description : Use when checked: returns findings."], bad),
            (["name: x", "description: Use when asked", "  vendors: verify the report."], bad),
            (["name: x", "description: Use when asked", "", "  vendors: verify the report."], bad),
            (["name: x", "description: Use when asked", "  about vendors and reports."], bad),
            (["name: x", "description:", '  "Use when asked: verify the report."'], bad),
            (["name: x", "description: >", "  Use when checked."], bad),
            (["name: x", 'description: "first line:', '  second: part"'], bad),
            (["name: x", "# release: note: retained", "description: ok"], []),
            (["name: x", "metadata: {owner: CSA}", "description: ok"], []),
            (["name: x", "description: see http://example.org/a"], []),
            (["name: x", 'description: "Use when checked: returns findings."'], []),
            (["name: x", "description: 'Use when checked: returns findings.'  # note"], []),
            (["name: x", 'description: "Use when asked": verify the report.'], bad),
            (["name: x", 'description: "Use when asked'], bad),
            (["name: x", 'description: "Say \\"hi\\": then go."'], []),
            (["name: x", "description: 'It''s fine: really.'"], []),
            (["name: x", "description: Use when asked", "# wording note", "  vendors: verify the report."], bad),
        ]:
            with self.subTest(lines=lines):
                self.assertEqual(cs.plain_scalar_errors(fm(lines)), want)

    def test_multiline_description_fails_full_check(self):
        t = tree_c()
        t["skills/pqc-start/SKILL.md"] = skill("pqc-start").replace(
            "description: Use when testing the checker.", "description: Use when testing\n\n  the checker: twice."
        )
        self.assertOneProblemNaming(self.run_check(t), "skills/pqc-start/SKILL.md")

    def test_nested_description_does_not_count(self):
        t = tree_c()
        t["skills/pqc-start/SKILL.md"] = skill("pqc-start").replace(
            "description: Use when testing the checker.", "metadata:\n  description: Use when testing the checker."
        )
        problems = self.run_check(t)
        self.assertOneProblemNaming(problems, "skills/pqc-start/SKILL.md")
        self.assertIn("description must be", problems[0])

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
