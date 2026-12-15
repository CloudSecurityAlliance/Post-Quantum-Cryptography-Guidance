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
        return c.check({"as_of": "2026-12-15", "notes": {"note.md": ""}, "records": records}, root, set(required))


def two_notes(records):
    with tempfile.TemporaryDirectory() as d:
        root = pathlib.Path(d)
        text = "".join(f"[x]({r['url']})\n" for r in records)
        for n in ("first.md", "note.md"):
            (root / n).write_text(text)
        return c.check({"as_of": "2026-12-15", "notes": {"first.md": "", "note.md": ""}, "records": records}, root, set())


class ResearchLogTest(unittest.TestCase):
    def test_repository_log_is_clean(self):
        self.assertEqual(c.check(LOG), [])

    def test_empty_log_and_missing_notes_fail(self):
        self.assertTrue(c.check({}))
        self.assertIn("as_of", " ".join(c.check(dict(LOG, as_of="2026-13-01"))))
        log = copy.deepcopy(LOG)
        del log["notes"]["docs/questions-from-the-news.md"]
        log["records"] = [r for r in log["records"] if "docs/questions-from-the-news.md" not in r["used_in"]]
        self.assertIn("required research note missing", " ".join(c.check(log)))

    def test_unlogged_link_and_stale_record_are_both_reported(self):
        text = ("[a](https://example.org/a) [ref][r] <https://example.org/auto> https://example.org/bare.\n"
                "[r]: https://example.org/ref\n[own](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/1) "
                "[other](https://github.com/CloudSecurityAlliance/other-repo) "
                "[sib](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance-examples) "
                "https://raw.githubusercontent.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/main/SKILLS.md\n")
        errs = " ".join(run(text, [rec()]))
        for u in ("example.org/a ", "example.org/ref", "example.org/auto", "example.org/bare ", "other-repo", "Guidance-examples"):
            self.assertIn(u, errs + " ")
        self.assertIn("doesn't link https://example.org/b", errs)
        self.assertNotIn("issues/1", errs)
        self.assertNotIn("SKILLS.md", errs)

    def test_inline_link_with_parentheses_is_kept_whole(self):
        url = "https://en.example.org/wiki/Nature_(journal)"
        self.assertEqual(run(f"[n]({url}).\n", [rec(url=url)]), [])

    def test_nested_parentheses_autolinks_and_sibling_repositories(self):
        url = "https://example.org/a_(b_(c))"
        sib = "https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance_"
        self.assertEqual(c.links(f"[s]({url}) <{sib}>"), {url, sib})
        self.assertEqual(c.links("[g](http-guide.md) _Source: https://example.org/report_"), {"https://example.org/report"})

    def test_unhashable_fields_are_reported_not_raised(self):
        errs = " ".join(run("", [rec(kind=[]), rec(rid={}, url="https://example.org/c"),
                                 rec("f", kind="hn_comment", coverage="cited_comment", finding_access=[]),
                                 rec("g", url="https://example.org/g", finding_access={"q1": []}),
                                 rec("h", url="https://example.org/h", findings=None, finding_access={"q1": "full"})]))
        self.assertIn("unknown kind", errs)
        self.assertIn("id must be a string", errs)
        self.assertIn("finding_access must be an object", errs)
        self.assertIn("g: finding_access q1", errs)
        self.assertIn("h: finding_access q1", errs)

    def test_source_cited_by_name_must_be_named(self):
        r = rec(access="cited_by_name", cited_as="NIST IR 8547")
        self.assertEqual(run("See NIST IR 8547.\n", [r]), [])
        self.assertIn("doesn't name", " ".join(run("Nothing here.\n", [r])))
        self.assertIn("go together", " ".join(run("See NIST IR 8547.\n", [dict(r, access="full")])))
        self.assertIn("distinctive", " ".join(run("See NIST IR 8547.\n", [dict(r, cited_as=" ")])))
        self.assertEqual(run("CRYSTALS-Kyber\n", [dict(r, cited_as="CRYSTALS-Kyber")]), [])

    def test_mailing_list_threads_and_messages(self):
        full = rec("t1", url="https://example.org/t1", kind="list_thread", coverage="digest_all_messages")
        part = rec("t2", url="https://example.org/t2", kind="list_thread", coverage="digest_sample")
        msg = rec("m1", url="https://example.org/m1", kind="list_message", coverage="cited_message")
        text = "[a](https://example.org/t1) [b](https://example.org/t2) [c](https://example.org/m1)\n"
        self.assertEqual(run(text, [full, part, msg]), [])
        errs = " ".join(run(text, [dict(full, coverage="full_tree"), part, dict(msg, coverage="digest_sample")]))
        self.assertIn("t1: list_thread needs coverage", errs)
        self.assertIn("m1: list_message needs coverage", errs)
        errs = " ".join(run(text, [dict(full, coverage=[]), part, dict(msg, coverage={})]))
        self.assertIn("t1: list_thread needs coverage", errs)
        self.assertIn("m1: list_message needs coverage", errs)
        both = rec("a", url="https://example.org/a", kind="linked_article", access="excerpt", findings=["x", "y"],
                   finding_access={"y": "sampled_digest"})
        self.assertEqual(run("[a](https://example.org/a)\n", [both]), [])
        self.assertTrue(run("[a](https://example.org/a)\n", [dict(both, finding_access={"y": "digest"})]))

    def test_full_trees_linked_articles_and_later_coverage(self):
        story = rec("s", kind="hn_story", coverage="full_tree")
        art = rec("a", url="https://example.org/a", kind="linked_article", access="excerpt")
        gone = rec("g", url="https://example.org/g", kind="linked_article", access="not_retrieved")
        text = "[b](https://example.org/b) [a](https://example.org/a) [g](https://example.org/g)\n"
        self.assertEqual(run(text, [story, art, gone]), [])
        two = rec("s", kind="hn_story", coverage="question_extraction", used_in=["first.md", "note.md"],
                  later_coverage={"note.md": "full_tree"})
        self.assertEqual(two_notes([two]), [])
        bad = [dict(two, later_coverage={"first.md": "full_tree"}),
               dict(two, id="t", url="https://example.org/t", later_coverage={"note.md": "first_page_default_order"}),
               dict(two, id="u", url="https://example.org/u", later_coverage=[]),
               dict(two, id="v", url="https://example.org/v", later_coverage={})]
        errs = " ".join(two_notes(bad))
        self.assertIn("s: later_coverage first.md", errs)
        self.assertIn("t: later_coverage note.md", errs)
        self.assertIn("u: later_coverage must be an object", errs)
        self.assertIn("v: later_coverage must give note.md", errs)
        summary = dict(two, later_coverage={"note.md": "from_summary"})
        self.assertEqual(two_notes([summary]), [])
        self.assertIn("s: hn_story needs coverage", " ".join(two_notes([dict(summary, coverage="from_summary")])))
        twice = dict(two, used_in=["first.md", "first.md"], later_coverage={"first.md": "full_tree"})
        self.assertIn("used_in names a note twice", " ".join(two_notes([twice])))

    def test_bad_records_are_reported(self):
        bad = [rec("x", kind="tweet"), rec("y", url="http://x"), rec("z", published="2026-02-30"),
               rec("w", findings="q1"), rec("v", access="question_extraction"), rec("u", kind="hn_story"),
               rec("t", url="https://example.org/b"), rec("b"), rec("b", url="https://example.org/c"), rec("s", finding_access={"q9": "full"}), rec("r", title=5),
               rec("q", kind="hn_story", coverage="first_page_default_order"), rec("p", finding_access=["x"])]
        errs = " ".join(run("[b](https://example.org/b)\n", bad))
        for want in ("unknown kind", "must be https", "isn't a real date", "must be a list", "need access",
                     "needs coverage", "same url", "duplicate id", "finding_access q9", "title must be a string",
                     "hn_story needs coverage", "finding_access must be an object"):
            self.assertIn(want, errs)


if __name__ == "__main__":
    unittest.main()
