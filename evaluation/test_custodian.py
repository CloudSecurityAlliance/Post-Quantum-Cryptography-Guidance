"""Offline tests for the custodian scripts (0.3.0 plan Part B1). Standard library only."""

import contextlib
import io
import json
import random
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import custodian as c  # noqa: E402
import harness  # noqa: E402

HN = "docs/hacker-news-threads.md"
IETF = "docs/ietf-mailing-lists.md"
PQC = "docs/nist-pqc-forum.md"


def rec(rid, kind, url, title="t", used_in=(HN,)):
    return {"id": rid, "kind": kind, "url": url, "title": title, "used_in": list(used_in), "findings": []}


def story(n, title="A story"):
    return rec("hn-%d" % n, "hn_story", "https://news.ycombinator.com/item?id=%d" % n, title)


def comment(n):
    return rec("hn-%d" % n, "hn_comment", "https://news.ycombinator.com/item?id=%d" % n)


def section(r, body=""):
    return "#### [%s](%s)\n%s\n" % (r["title"], r["url"], body)


def notes(**over):
    base = {HN: "# HN\n", IETF: "# IETF\n", PQC: "# PQC\n"}
    for d in c.EXCLUDED_DOCS:
        base[d] = "# excluded\n"
    base.update(over)
    return base


class Resolve(unittest.TestCase):
    def test_identifier_rules_and_sections(self):
        s, cm = story(1), comment(2)
        art = rec("hn-1-article", "linked_article", "https://example.org/a")
        th = rec("pqc-forum-T1", "list_thread", "https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/T1", used_in=(PQC,))
        msg = rec("pqc-forum-msg-M", "list_message",
                  "https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/T1/m/M", used_in=(PQC,))
        news = rec("bbc", "news_article", "https://bbc.example/x")
        n = notes(**{HN: section(s, "- [comment](%s)" % cm["url"]), PQC: section(th)})
        parents, ties, _ = c.resolve([s, cm, art, th, msg, news], n, {})
        self.assertEqual(parents, {"hn-1": "hn-1", "hn-2": "hn-1", "hn-1-article": "hn-1", "pqc-forum-T1": "pqc-forum-T1",
                                   "pqc-forum-msg-M": "pqc-forum-T1", "bbc": "bbc"})
        self.assertEqual(ties, set())

    def test_an_uncited_comment_is_an_error(self):
        with self.assertRaisesRegex(c.CustodianError, "hn-2 resolves to no thread"):
            c.resolve([story(1), comment(2)], notes(**{HN: section(story(1))}), {})

    def test_a_comment_cited_under_two_threads_is_an_error(self):
        a, b, cm = story(1, "A"), story(3, "B"), comment(2)
        body = "[c](%s)" % cm["url"]
        with self.assertRaisesRegex(c.CustodianError, "hn-2 resolves to"):
            c.resolve([a, b, cm], notes(**{HN: section(a, body) + section(b, body)}), {})

    def test_an_override_resolves_a_comment_no_section_cites(self):
        parents, _, _ = c.resolve([story(1), comment(2)], notes(**{HN: section(story(1))}), {"hn-2": "hn-1"})
        self.assertEqual(parents["hn-2"], "hn-1")

    def test_an_override_to_a_non_thread_is_an_error(self):
        with self.assertRaisesRegex(c.CustodianError, "not a thread record"):
            c.resolve([story(1), comment(2), comment(3)], notes(**{HN: section(story(1))}), {"hn-2": "hn-3", "hn-3": "hn-1"})

    def test_another_threads_record_cited_in_a_section_ties_the_threads(self):
        a, b = story(1, "A"), story(3, "B")
        art = rec("hn-1-article", "linked_article", "https://example.org/a")
        parents, ties, _ = c.resolve([a, b, art], notes(**{HN: section(a) + section(b, "[x](%s)" % art["url"])}), {})
        self.assertEqual(parents["hn-1-article"], "hn-1")
        self.assertEqual(ties, {("hn-1", "hn-3")})

    def test_a_forum_thread_logged_as_a_linked_article_joins_the_story(self):
        s = story(1)
        art = rec("hn-1-article", "linked_article", "https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/G0",
                  used_in=(HN, PQC))
        msg = rec("pqc-forum-msg-M", "list_message", "https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/G0/m/M",
                  used_in=(PQC,))
        parents, _, _ = c.resolve([s, art, msg], notes(**{HN: section(s), PQC: "#### [G0](%s)\n[m](%s)\n" % (art["url"], msg["url"])}), {})
        self.assertEqual(parents["pqc-forum-msg-M"], "hn-1")

    def test_the_real_research_log_resolves(self):
        records = c.load_records()
        parents, _, _ = c.resolve(records, c.read_notes(), json.loads(c.PARENTS.read_text())["parents"])
        self.assertEqual(len(parents), len(records))


class Exclude(unittest.TestCase):
    def setUp(self):
        self.a, self.b, self.d = story(1, "A"), story(3, "B"), story(5, "D")
        self.cm = comment(2)
        self.records = [self.a, self.b, self.d, self.cm]
        self.notes = notes(**{HN: section(self.a, "[c](%s)" % self.cm["url"]) + section(self.b) + section(self.d)})
        self.parents, self.ties, _ = c.resolve(self.records, self.notes, {})

    def excluded(self, issue_texts=None, n=None):
        return c.excluded_threads(self.records, self.parents, n or self.notes, issue_texts or {})

    def test_a_comment_used_in_an_excluded_note_excludes_its_story(self):
        self.cm["used_in"].append("docs/community-research-findings.md")
        self.assertIn("hn-1", self.excluded())
        self.assertNotIn("hn-3", self.excluded())

    def test_a_link_in_an_excluded_doc_excludes_the_thread(self):
        n = dict(self.notes, **{"docs/misconceptions.md": "see %s" % self.b["url"]})
        self.assertIn("hn-3", self.excluded(n=n))

    def test_an_issue_link_to_a_note_section_excludes_the_threads_it_cites(self):
        hn = "# HN\n\n### Beliefs not covered\n\n- seen in [x](%s)\n\n## The threads\n\n" % self.b["url"]
        n = dict(self.notes, **{HN: hn + self.notes[HN][5:]})
        text = ("From https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/main/"
                "docs/hacker-news-threads.md#beliefs-not-covered")
        out = self.excluded({159: text}, n)
        self.assertIn("hn-3", out)
        self.assertNotIn("hn-1", out)

    def test_an_issue_naming_a_record_excludes_its_thread(self):
        self.assertIn("hn-1", self.excluded({120: "see hn-2 for the question"}))

    def test_new_adopter_questions_in_list_notes_exclude_but_catalog_tags_alone_do_not(self):
        t1 = rec("ietf-a", "list_thread", "https://mailarchive.ietf.org/arch/msg/tls/A", "A", (IETF,))
        t2 = rec("ietf-b", "list_thread", "https://mailarchive.ietf.org/arch/msg/tls/B", "B", (IETF,))
        body1 = "\n**For adopters.**\n\n- How do I read the registry?\n- Hybrid everywhere? (MC26)\n"
        body2 = "\n**For adopters.**\n\n- Is it broken now? (MC01)\n\n**Outcome in the thread.** none\n"
        n = notes(**{IETF: section(t1, body1) + section(t2, body2)})
        parents, _, _ = c.resolve([t1, t2], n, {})
        out = c.excluded_threads([t1, t2], parents, n, {})
        self.assertIn("ietf-a", out)
        self.assertNotIn("ietf-b", out)

    def test_an_exclusion_reaches_tied_threads(self):
        self.assertEqual(set(c.eligible(self.records, {"hn-1": {"x"}}, {("hn-1", "hn-3")})), {"hn-5"})


class Families(unittest.TestCase):
    def test_first_matching_rule_wins_and_unmatched_titles_stand_alone(self):
        self.assertEqual(c.family_of("ML-KEM in TLS 1.3"), "tls-and-key-exchange")
        self.assertEqual(c.family_of("LMS signatures for firmware"), "stateful-hash-signatures")
        self.assertEqual(c.family_of("How long until quantum computers break RSA?"), "quantum-computing-and-timelines")
        self.assertEqual(c.family_of("Got PQC?"), "single:got-pqc")

    def test_identical_unmatched_titles_share_a_family(self):
        threads = {"a": story(1, "Got PQC?"), "b": story(2, "Got PQC?")}
        self.assertEqual(c.families(threads, set()), {"single:got-pqc": ["a", "b"]})

    def test_tied_threads_merge_their_families(self):
        threads = {"a": story(1, "Kyber"), "b": story(2, "Bitcoin"), "c": story(3, "Got PQC?")}
        fams = c.families(threads, {("a", "b")})
        self.assertEqual(fams, {"cryptocurrency+kem-schemes": ["a", "b"], "single:got-pqc": ["c"]})


class Split(unittest.TestCase):
    def test_whole_families_two_in_three_to_validation(self):
        out = c.assign(["f%d" % i for i in range(9)], random.Random(1))
        self.assertEqual(sorted(out.values()).count("validation"), 6)
        self.assertEqual(out, c.assign(["f%d" % i for i in range(9)], random.Random(1)))

    def test_quotas_shrink_and_report_the_minimum(self):
        self.assertEqual(c.quotas("validation", 14)["cases"], 20)
        q = c.quotas("validation", 4)
        self.assertEqual((q["cases"], q["safety"], q["ordinary"]), (12, 6, 6))
        self.assertTrue(q["shortfall"])
        self.assertEqual(q["below_minimum"], ["families"])
        self.assertEqual(c.quotas("holdout-b", 1)["below_minimum"], ["cases", "ordinary"])
        self.assertEqual(c.quotas("holdout-b", 4)["below_minimum"], [])

    def test_packets_hold_only_their_sides_summaries_without_catalog_tags(self):
        threads = {"hn-1": story(1, "A"), "hn-3": story(3, "B")}
        fams = {"fa": ["hn-1"], "fb": ["hn-3"]}
        summaries = {"hn-1": "Positions echo MC05 (MC05).\n**For adopters.**\n- Is it broken now? (MC01, MC02)\n- How to test?",
                     "hn-3": "other side text"}
        p = c.packet("validation", {"fa": "validation", "fb": "holdout-b"}, fams, threads, summaries)
        self.assertNotIn("Is it broken now?", p)
        self.assertIn("How to test?", p)
        self.assertIn("Positions echo", p)
        self.assertNotIn("MC0", p)
        self.assertNotIn("other side text", p)

    def test_split_writes_privately_prints_counts_only_and_draws_once(self):
        threads = {"hn-%d" % i: story(i, "Unique title %d" % i) for i in range(12)}
        fams = c.families(threads, set())
        summaries = {t: "SECRET-SUMMARY-%s" % t for t in threads}
        gone = story(99, "Excluded thread")
        fake = ([gone] + list(threads.values()), {}, {}, threads, fams, summaries)
        with tempfile.TemporaryDirectory() as d, mock.patch.object(harness, "PRIVATE_ROOT", Path(d)), \
                mock.patch.object(c, "build", return_value=fake), \
                mock.patch.object(c, "PUBLIC_EXCLUDED", Path(d) / "public-excluded.json"), \
                mock.patch.object(c, "LOG", Path(d) / "log.json"):
            (Path(d) / "log.json").write_text('{"as_of": "2026-12-15", "records": []}')
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                self.assertEqual(c.main(["split"]), 0)
            shown = buf.getvalue()
            self.assertNotIn("SECRET-SUMMARY", shown)
            self.assertNotIn("Unique title", shown)
            out = Path(d) / "custodian" / "split"
            manifest = json.loads((out / "split.json").read_text())
            self.assertEqual(set(manifest["assignment"].values()), {"validation", "holdout-b"})
            both = (out / "packet-validation.md").read_text() + (out / "packet-holdout-b.md").read_text()
            self.assertEqual(both.count("SECRET-SUMMARY"), 12)
            self.assertEqual(json.loads((Path(d) / "public-excluded.json").read_text())["threads"], ["hn-99"])
            # a retry finishes the saved split: same seed and assignment, a lost packet rewritten
            (out / "packet-holdout-b.md").unlink()
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(c.main(["split"]), 0)
            self.assertEqual(json.loads((out / "split.json").read_text()), manifest)
            self.assertTrue((out / "packet-holdout-b.md").exists())
            # different sources never get a second draw
            fake2 = (fake[0], {}, {}, threads, dict(fams, extra=["hn-1"]), summaries)
            with mock.patch.object(c, "build", return_value=fake2), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(c.main(["split"]), 2)
            (Path(d) / "public-excluded.json").write_text('{"threads": []}')
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(c.main(["split"]), 2)       # a different frozen list stands

    def test_a_split_never_rewrites_a_packet_with_other_bytes(self):
        threads = {"hn-%d" % i: story(i, "Unique title %d" % i) for i in range(12)}
        fams = c.families(threads, set())
        summaries = {t: "summary %s" % t for t in threads}
        fake = (list(threads.values()), {}, {}, threads, fams, summaries)
        with tempfile.TemporaryDirectory() as d, mock.patch.object(harness, "PRIVATE_ROOT", Path(d)), \
                mock.patch.object(c, "PUBLIC_EXCLUDED", Path(d) / "public-excluded.json"), \
                mock.patch.object(c, "LOG", Path(d) / "log.json"), contextlib.redirect_stdout(io.StringIO()), \
                contextlib.redirect_stderr(io.StringIO()):
            (Path(d) / "log.json").write_text('{"as_of": "2026-12-15", "records": []}')
            with mock.patch.object(c, "build", return_value=fake):
                self.assertEqual(c.main(["split"]), 0)
            out = Path(d) / "custodian" / "split"
            self.assertEqual(set(json.loads((out / "split.json").read_text())["packets"]), {"validation", "holdout-b"})
            reworded = dict(summaries, **{"hn-1": "summary reworded"})
            (out / "packet-validation.md").unlink()
            with mock.patch.object(c, "build", return_value=fake[:5] + (reworded,)):
                self.assertEqual(c.main(["split"]), 2)          # the delivered packets are fixed
            self.assertFalse((out / "packet-validation.md").exists())
            (out / "packet-holdout-b.md").write_text("edited")
            with mock.patch.object(c, "build", return_value=fake):
                self.assertEqual(c.main(["split"]), 2)          # a packet on disk must be the recorded one

    def test_ssh_threads_share_a_family_whichever_scheme_they_name(self):
        self.assertEqual(c.family_of("Standalone ML-DSA for SSH host and user authentication"), "ssh")
        self.assertEqual(c.family_of("OpenSSH 10 defaults to ML-KEM"), "ssh")
        self.assertEqual(c.family_of("ML-DSA signatures in TLS"), "signature-schemes")

    def test_split_refuses_a_private_root_inside_the_checkout(self):
        with mock.patch.object(harness, "PRIVATE_ROOT", c.ROOT / "evaluation" / "zz-private"), \
                mock.patch.object(c, "build", side_effect=AssertionError("must refuse first")):
            with self.assertRaises(SystemExit):
                c.main(["split"])
        self.assertFalse((c.ROOT / "evaluation" / "zz-private").exists())


class Fixes(unittest.TestCase):
    """Combined review, round 1."""

    def test_threads_whose_questions_are_marked_new_are_excluded(self):
        t1, t2 = story(1, "A"), story(3, "B")
        n = notes(**{HN: section(t1, "\n**Questions and misconceptions.**\n\n- Can I wait? (new)\n") +
                     section(t2, "\n**Questions and misconceptions.**\n\n- Is it broken now? (MC01)\n")})
        parents, _, inferred = c.resolve([t1, t2], n, {})
        out = c.excluded_threads([t1, t2], parents, n, {}, inferred)
        self.assertIn("hn-1", out)
        self.assertNotIn("hn-3", out)

    def test_an_excluded_comment_needs_a_verified_parent(self):
        s, cm = story(1), comment(2)
        cm["used_in"] = [HN, "docs/community-research-findings.md"]
        n = notes(**{HN: section(s, "[c](%s)" % cm["url"])})
        parents, _, inferred = c.resolve([s, cm], n, {})
        with self.assertRaisesRegex(c.CustodianError, "verify it"):
            c.excluded_threads([s, cm], parents, n, {}, inferred)
        parents, _, inferred = c.resolve([s, cm], n, {"hn-2": "hn-1"})
        self.assertIn("hn-1", c.excluded_threads([s, cm], parents, n, {}, inferred))

    def test_a_source_cited_in_a_thread_section_ties_the_thread_to_it(self):
        s = story(1)
        news = rec("nsa", "news_article", "https://nsa.example/p", used_in=("docs/questions-from-the-news.md",))
        n = notes(**{HN: section(s, "[press](%s)" % news["url"])})
        parents, ties, inferred = c.resolve([s, news], n, {})
        self.assertEqual(ties, {("hn-1", "nsa")})
        excluded = c.excluded_threads([s, news], parents, n, {}, inferred)
        self.assertEqual(c.eligible([s, news], excluded, ties), {})

    def test_threads_sharing_an_untagged_question_share_a_family(self):
        threads = {"hn-1": story(1, "Kyber"), "hn-3": story(3, "Bitcoin")}
        summaries = {"hn-1": "**Questions and misconceptions.**\n\n- Can migration wait? Some say yes.\n",
                     "hn-3": "**Questions and misconceptions.**\n\n- Can migration wait?\n"}
        ties = c.question_ties(list(threads), summaries)
        self.assertEqual(ties, {("hn-1", "hn-3")})
        self.assertEqual(len(c.families(threads, ties)), 1)
        tagged = {k: v.replace("?", "? (MC12)") for k, v in summaries.items()}
        self.assertEqual(c.question_ties(list(threads), tagged), set())

    def test_packets_leave_out_catalog_tagged_questions(self):
        threads = {"hn-1": story(1, "A")}
        summary = "**Questions and misconceptions.**\n\n- Can signature migration wait? (MC12)\n- How do I test it?\n"
        p = c.packet("validation", {"fa": "validation"}, {"fa": ["hn-1"]}, threads, {"hn-1": summary})
        self.assertNotIn("signature migration", p)
        self.assertIn("How do I test it?", p)

if __name__ == "__main__":
    unittest.main()
