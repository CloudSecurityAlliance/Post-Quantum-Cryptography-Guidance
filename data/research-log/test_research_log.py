# SPDX-License-Identifier: MIT
import copy, json, pathlib, tempfile, unittest
import check_research_log as c

HERE = pathlib.Path(__file__).resolve().parent
LOG = json.loads((HERE / "sources.json").read_text())


def rec(rid="b", url="https://example.org/b", **k):
    r = {"id": rid, "kind": "blog", "title": "B", "url": url, "published": None, "research_date": "2026-12-14",
         "access": "full", "used_in": ["note.md"], "findings": []}
    r.update(k)
    return r


def run(text, records, required=("note.md",)):
    with tempfile.TemporaryDirectory() as d:
        root = pathlib.Path(d)
        (root / "note.md").write_text(text)
        return c.check({"notes": {"note.md": ""}, "records": records}, root, set(required))


class ResearchLogTest(unittest.TestCase):
    def test_repository_log_is_clean(self):
        self.assertEqual(c.check(LOG), [])

    def test_empty_log_and_missing_notes_fail(self):
        self.assertTrue(c.check({}))
        log = copy.deepcopy(LOG)
        del log["notes"]["docs/questions-from-the-news.md"]
        log["records"] = [r for r in log["records"] if "docs/questions-from-the-news.md" not in r["used_in"]]
        self.assertIn("required research note missing", " ".join(c.check(log)))

    def test_unlogged_link_and_stale_record_are_both_reported(self):
        text = ("[a](https://example.org/a) [ref][r] <https://example.org/auto> https://example.org/bare.\n"
                "[r]: https://example.org/ref\n[own](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/1) "
                "[other](https://github.com/CloudSecurityAlliance/other-repo)\n")
        errs = " ".join(run(text, [rec()]))
        for u in ("example.org/a ", "example.org/ref", "example.org/auto", "example.org/bare ", "other-repo"):
            self.assertIn(u, errs + " ")
        self.assertIn("doesn't link https://example.org/b", errs)
        self.assertNotIn("issues/1", errs)

    def test_source_cited_by_name_must_be_named(self):
        r = rec(access="cited_by_name", cited_as="NIST IR 8547")
        self.assertEqual(run("See NIST IR 8547.\n", [r]), [])
        self.assertIn("doesn't name", " ".join(run("Nothing here.\n", [r])))

    def test_bad_records_are_reported(self):
        bad = [rec("x", kind="tweet"), rec("y", url="http://x"), rec("z", published="2026-02-30"),
               rec("w", findings="q1"), rec("v", access="question_extraction"), rec("u", kind="hn_story"),
               rec("t", url="https://example.org/b"), rec("b"), rec("b", url="https://example.org/c"), rec("s", finding_access={"q9": "full"})]
        errs = " ".join(run("[b](https://example.org/b)\n", bad))
        for want in ("unknown kind", "must be https", "isn't a real date", "must be a list", "need access",
                     "need coverage", "same url", "duplicate id", "finding_access"):
            self.assertIn(want, errs)


if __name__ == "__main__":
    unittest.main()
