# SPDX-License-Identifier: MIT
import copy, json, pathlib, re, unittest
import check_statements as c

HERE = pathlib.Path(__file__).resolve().parent
DOC = json.loads((HERE / "statements.json").read_text(encoding="utf-8"))
LINKS = {"timeline": {"t-2027": {"urls": {"https://example.org/a"}, "year": "2027"}}, "readiness": {"r-1"}}


def doc(**records):
    """A small valid document: one source, one record linking to milestone t-2027."""
    d = {"schema_version": "0.1", "as_of": "2026-12-23", "status": "test", "description": "test",
         "sources": {"a": {"publisher": "Example", "label": "A", "url": "https://example.org/a", "published": "2026-12-01", "updated": None}},
         "records": [{"id": "ex-1", "publisher": "Example", "functions": ["cloud"], "source": "a",
                      "plans": [{"text": "Finish key exchange", "by": "2027-Q2", "timeline_id": "t-2027"}],
                      "capabilities": [{"text": "Hybrid TLS", "readiness_id": "r-1"}],
                      "advice": [{"text": "Use TLS 1.3", "audience": "customers", "by": None}],
                      "reviewed_on": "2026-12-23", "revision_status": "current", "supersedes": None}],
         "gaps": [{"subject": "Other", "functions": ["identity"], "searched_on": "2026-12-22", "note": None}]}
    d["records"][0].update(records)
    return d


def check(d):
    return c.problems(d, LINKS)


class StatementsTest(unittest.TestCase):
    def test_repository_register_is_clean_and_index_current(self):
        self.assertEqual(c.problems(DOC), [])
        page = (HERE / "index.md").read_text(encoding="utf-8")
        block = re.search(re.escape(c.BEGIN) + r".*?" + re.escape(c.END), page, re.S).group(0)
        self.assertEqual(block, c.render(DOC))

    def test_minimal_document_is_valid(self):
        self.assertEqual(check(doc()), [])

    def test_malformed_top_level_is_reported_not_crashed(self):
        self.assertTrue(check([]))
        self.assertTrue(check({}))
        d = doc()
        d["records"] = "x"
        self.assertIn("records", " ".join(check(d)))

    def test_unknown_function_and_audience_fail(self):
        self.assertIn("functions", " ".join(check(doc(functions=["blockchain"]))))
        self.assertIn("functions", " ".join(check(doc(functions=[]))))
        d = doc()
        d["records"][0]["advice"][0]["audience"] = "everyone"
        self.assertIn("audience", " ".join(check(d)))

    def test_by_accepts_stated_precisions_only(self):
        for ok in ("2027", "2027-Q4", "2027-H1", "2027-03", "2027-03-15"):
            self.assertTrue(c.is_by(ok), ok)
        for bad in ("2027-Q5", "early 2027", "2027-13", "2027-02-30", "27", 2027):
            self.assertFalse(c.is_by(bad), bad)

    def test_dangling_or_mismatched_links_fail(self):
        d = doc()
        d["records"][0]["plans"][0]["timeline_id"] = "missing"
        self.assertIn("not a milestone", " ".join(check(d)))
        d = doc()
        d["records"][0]["capabilities"][0]["readiness_id"] = "missing"
        self.assertIn("not a record in readiness.json", " ".join(check(d)))
        d = doc()
        d["sources"]["a"]["url"] = "https://example.org/other"
        self.assertIn("does not cite this record's source", " ".join(check(d)))
        d = doc()
        d["records"][0]["plans"][0]["by"] = "2028"
        self.assertIn("is not in 2027", " ".join(check(d)))

    def test_fragment_is_ignored_when_matching_a_milestone_source(self):
        d = doc()
        d["sources"]["a"]["url"] = "https://example.org/a#section"
        self.assertEqual(check(d), [])

    def test_praise_is_rejected(self):
        d = doc()
        d["records"][0]["plans"][0]["text"] = "Industry-leading key exchange"
        self.assertIn("praise", " ".join(check(d)))
        d = doc()
        d["gaps"][0]["subject"] = "The world's leading vendor"
        self.assertIn("praise", " ".join(check(d)))

    def test_gap_note_cannot_judge_the_vendor(self):
        for note in ("Has no plan.", "Lags behind its peers.", "Failed to publish."):
            d = doc()
            d["gaps"][0]["note"] = note
            self.assertIn("judges the vendor", " ".join(check(d)), note)
        d = doc()
        d["gaps"][0]["note"] = "The page found was an explainer."
        self.assertEqual(check(d), [])

    def test_empty_record_and_unused_source_fail(self):
        self.assertIn("records nothing", " ".join(check(doc(plans=[], capabilities=[], advice=[]))))
        d = doc()
        d["sources"]["b"] = dict(d["sources"]["a"], url="https://example.org/b")
        self.assertIn("defined but not used", " ".join(check(d)))

    def test_one_record_per_publication(self):
        d = doc()
        d["records"].append(dict(copy.deepcopy(d["records"][0]), id="ex-2"))
        self.assertIn("one record per publication", " ".join(check(d)))

    def test_supersession_rules(self):
        d = doc()
        d["sources"]["b"] = dict(d["sources"]["a"], url="https://example.org/b")
        new = dict(copy.deepcopy(d["records"][0]), id="ex-2", source="b", supersedes="ex-1")
        new["plans"][0]["timeline_id"] = None
        d["records"].append(new)
        self.assertIn("revision_status", " ".join(check(d)))  # ex-1 must be marked superseded
        d["records"][0]["revision_status"] = "superseded"
        self.assertEqual(check(d), [])
        d["records"][1]["publisher"] = "Someone else"
        self.assertIn("different publisher", " ".join(check(d)))
        d = doc(supersedes="ex-1")
        self.assertIn("not another record", " ".join(check(d)))

    def test_reviewed_after_as_of_fails(self):
        self.assertIn("after as_of", " ".join(check(doc(reviewed_on="2027-01-01"))))

    def test_render_attributes_and_orders_alphabetically(self):
        d = doc()
        d["sources"]["b"] = dict(d["sources"]["a"], url="https://example.org/b")
        d["records"].insert(0, dict(copy.deepcopy(d["records"][0]), id="zz-1", publisher="Zed", source="b",
                                    plans=[{"text": "Plan", "by": None, "timeline_id": None}]))
        self.assertEqual(check(d), [])
        page = c.render(d)
        self.assertIn("per the publisher", page)
        self.assertLess(page.index("| Example |"), page.index("| Zed |"))
        self.assertIn("not about the vendor's plans", page)

    def test_markdown_in_text_cannot_break_the_table(self):
        d = doc()
        d["records"][0]["plans"][0]["text"] = "Pipe | inside"
        self.assertIn("Pipe \\| inside", c.render(d))


if __name__ == "__main__":
    unittest.main()
