# SPDX-License-Identifier: MIT
import contextlib, copy, io, json, pathlib, re, tempfile, unittest
from unittest import mock
import check_statements as c

HERE = pathlib.Path(__file__).resolve().parent
DOC = json.loads((HERE / "statements.json").read_text(encoding="utf-8"))
def M(date=None, year="2027", quarter=None, precision="year", month=None):
    return {"urls": {"https://example.org/a"}, "date": date, "year": year, "quarter": quarter, "month": month, "precision": precision}


LINKS = {"timeline": {"t-2027": M(precision="end_of_year"), "t-day": M(date="2027-03-15", precision="day"),
                      "t-q2": M(quarter=2, precision="quarter_end"), "t-mid": M(precision="mid_year"),
                      "t-q-year": M(quarter=2, precision="year"),
                      "t-q-dated": M(date="2027-06-30", quarter=2, precision="quarter_end"),
                      "t-month": M(month=3, precision="month"),
                      "t-month-dated": M(date="2027-03-31", month=3, precision="month"),
                      "t-m1": M(month=1, precision="month"), "t-m6": M(month=6, precision="month"),
                      "t-m7": M(month=7, precision="month"), "t-m12": M(month=12, precision="month"),
                      "t-m4": M(month=4, precision="month"), "t-m10": M(month=10, precision="month"),
                      "t-m-year": M(month=3, precision="year"), "t-m-noyear": M(month=3, year=None, precision="month"),
                      "t-month-none": M(precision="month"),
                      "t-week": M(precision="week"),
                      "t-day-undated": M(precision="day")},
         "readiness": {"r-1"}, "errors": []}


def doc(**fields):
    """A small valid document: one source, one record linking to milestone t-2027, one gap."""
    d = {"schema_version": "0.1", "as_of": "2026-12-23", "status": "test", "description": "test",
         "sources": {"a": {"publisher": "Example", "label": "A", "url": "https://example.org/a", "published": "2026-12-01", "updated": None}},
         "records": [{"id": "ex-1", "publisher": "Example", "functions": ["cloud"], "source": "a", "coverage": "full",
                      "plans": [{"text": "Finish key exchange", "by": "2027", "timeline_id": "t-2027"}],
                      "capabilities": [{"text": "Hybrid TLS", "readiness_id": "r-1"}],
                      "advice": [{"text": "Use TLS 1.3", "audience": "customers", "by": None}],
                      "reviewed_on": "2026-12-23", "revision_status": "current", "supersedes": None}],
         "sweeps": [{"function": "identity", "completed_on": "2026-12-22", "note": "Identity providers in the register's scope; searches logged on the issue."}],
         "gaps": [{"subject": "Other", "functions": ["identity"], "searched_on": "2026-12-22", "note": "Searched for a statement; none found."}]}
    d["records"][0].update(fields)
    return d


def second(d, rid="ex-2", **fields):
    """Add a second source and a record using it, with no timeline link."""
    d["sources"]["b"] = dict(d["sources"]["a"], url="https://example.org/b")
    r = dict(copy.deepcopy(d["records"][0]), id=rid, source="b")
    r["plans"] = [{"text": "Plan", "by": None, "timeline_id": None}]
    r.update(fields)
    d["records"].append(r)
    return d


def check(d, links=LINKS):
    return c.problems(d, links)


def joined(d, links=LINKS):
    return " ".join(check(d, links))


class RepositoryTest(unittest.TestCase):
    def test_repository_register_is_clean_and_index_current(self):
        self.assertEqual(c.problems(DOC), [])
        page = (HERE / "index.md").read_text(encoding="utf-8")
        block = re.search(re.escape(c.BEGIN) + r".*?" + re.escape(c.END), page, re.S).group(0)
        self.assertEqual(block, c.render(DOC))


class ShapeTest(unittest.TestCase):
    def test_minimal_document_is_valid(self):
        self.assertEqual(check(doc()), [])

    def test_malformed_top_level_is_reported_not_crashed(self):
        self.assertTrue(check([]))
        self.assertTrue(check({}))
        d = doc()
        d["records"] = "x"
        self.assertIn("records", joined(d))
        d = doc()
        d["extra"] = 1
        self.assertIn("keys must be exactly", joined(d))

    def test_malformed_nested_values_are_reported_not_crashed(self):
        d = doc()
        d["sources"]["a"] = "x"  # a record still points at it, with a linked plan
        self.assertIn("source a: needs exactly", joined(d))
        for bad in ("x", None, 3):
            d = doc()
            d["records"].append(bad)
            self.assertIn("must be a JSON object", joined(d))
            d = doc()
            d["records"][0]["plans"].append(bad)
            self.assertIn("must have exactly", joined(d))
            d = doc()
            d["gaps"].append(bad)
            self.assertIn("must have exactly", joined(d))
        d = doc()
        d["records"][0] = {k: d["records"][0][k] for k in reversed(c.FIELDS)}
        self.assertIn("out of order", joined(d))

    def test_wrong_types_in_dates_and_addresses_are_reported(self):
        for k, v in (("published", 2026), ("updated", "2026-02-30"), ("url", 1), ("url", "http://example.org/a")):
            d = doc()
            d["sources"]["a"][k] = v
            self.assertTrue(check(d), (k, v))
        d = doc()
        d["sources"]["a"]["date_note"] = ""
        self.assertIn("date_note", joined(d))
        self.assertIn("reviewed_on", joined(doc(reviewed_on=20261223)))
        d = doc()
        d["gaps"][0]["searched_on"] = None
        self.assertIn("searched_on", joined(d))

    def test_ids_functions_and_audiences(self):
        d = doc()
        d["records"].append(copy.deepcopy(d["records"][0]))
        self.assertIn("used 2 times", joined(d))
        d = doc()
        d["records"].append(copy.deepcopy(d["records"][0]))
        d["records"][0]["extra"] = 1  # a malformed first copy must not hide the duplicate
        self.assertIn("used 2 times", joined(d))
        self.assertIn("lower-case", joined(doc(id="Ex_1")))
        self.assertIn("functions", joined(doc(functions=["blockchain"])))
        self.assertIn("functions", joined(doc(functions=[])))
        self.assertIn("functions", joined(doc(functions=["cloud", "cloud"])))
        d = doc()
        d["records"][0]["advice"][0]["audience"] = "everyone"
        self.assertIn("audience", joined(d))

    def test_empty_record_unused_source_and_shared_source_fail(self):
        self.assertIn("records nothing", joined(doc(plans=[], capabilities=[], advice=[])))
        d = doc()
        d["sources"]["b"] = dict(d["sources"]["a"], url="https://example.org/b")
        self.assertIn("defined but not used", joined(d))
        d = doc()
        d["records"].append(dict(copy.deepcopy(d["records"][0]), id="ex-2"))
        self.assertIn("one record per publication", joined(d))

    def test_reviewed_after_as_of_or_before_publication_fails(self):
        self.assertIn("after as_of", joined(doc(reviewed_on="2027-01-01")))
        self.assertIn("before its source was published", joined(doc(reviewed_on="2026-11-30")))

    def test_coverage(self):
        self.assertIn("coverage must be", joined(doc(coverage="partial")))
        self.assertIn("coverage must be", joined(doc(coverage=None)))
        self.assertIn("plans_only", joined(doc(coverage="plans_only")))  # it has capabilities and advice
        self.assertEqual(check(doc(coverage="plans_only", capabilities=[], advice=[])), [])

    def test_two_sources_for_one_address_fail_but_fragments_distinguish(self):
        d = doc()
        d["sources"]["b"] = dict(d["sources"]["a"], url="https://example.org/a/")
        d["records"].append(dict(copy.deepcopy(d["records"][0]), id="ex-2", source="b"))
        self.assertIn("same address as source a", joined(d))
        d["sources"]["b"]["url"] = "https://example.org/a#second-announcement"  # one page, two announcements
        self.assertEqual(check(d), [])

    def test_source_dates(self):
        d = doc()
        d["sources"]["a"]["published"] = "2027-01-02"
        self.assertIn("dated after as_of", joined(d))
        d = doc()
        d["sources"]["a"]["updated"] = "2026-11-01"
        self.assertIn("is before published", joined(d))
        d = doc(reviewed_on="2026-12-05")
        d["sources"]["a"]["updated"] = "2026-12-10"
        self.assertIn("before its source's last update", joined(d))
        d = doc()
        d["sources"]["a"].update(published="2026-12-05", updated="2026-12")  # mixed precision: the month contains the day
        self.assertEqual(check(d), [])
        d["sources"]["a"]["updated"] = "2026-11"
        self.assertIn("is before published", joined(d))

    def test_malformed_values_anywhere_are_reported_not_crashed(self):
        base = doc()
        paths = [("records", 0, k) for k in c.FIELDS] + [("sources", "a", k) for k in base["sources"]["a"]] + \
                [("gaps", 0, k) for k in c.GAP_FIELDS] + [("sweeps", 0, k) for k in c.SWEEP_FIELDS] + [("records", 0, k, 0, f) for k, fs in c.ITEM_FIELDS.items() for f in fs] + \
                [(k,) for k in c.TOP]
        for path in paths:
            for bad in ([], {}, 1, 1.5, True, None, "", "x"):
                d = copy.deepcopy(base)
                node = d
                for key in path[:-1]:
                    node = node[key]
                node[path[-1]] = bad
                try:
                    result = check(d)
                except Exception as e:  # pragma: no cover - the failure message is the point
                    self.fail(f"{path} = {bad!r} raised {type(e).__name__}: {e}")
                self.assertIsInstance(result, list)
                if bad in (1.5, True):
                    self.assertTrue(result, f"{path} = {bad!r} was not reported")

    def test_duplicate_gap_subject_fails(self):
        d = doc()
        d["gaps"].append(dict(d["gaps"][0]))
        self.assertIn("listed 2 times", joined(d))
        d = doc()
        d["gaps"] = ["not a gap", dict(d["gaps"][0]), dict(d["gaps"][0])]  # a malformed gap before the pair must not hide it
        self.assertIn("listed 2 times", joined(d))


class DatesAndLinksTest(unittest.TestCase):
    def test_by_accepts_stated_precisions_only(self):
        for ok in ("2027", "2027-Q4", "2027-H1", "2027-03", "2027-03-15", "1900", "2099", "2099-12-31"):
            self.assertTrue(c.is_by(ok), ok)
        d = doc()
        d["records"][0]["advice"][0]["by"] = "early 2027"
        self.assertIn("by", joined(d))
        self.assertTrue(check(d))
        for bad in ("2027-Q5", "early 2027", "2027-13", "2027-02-30", "27", 2027, None, "0000", "1899-Q1", "2100", "0001-01-01", "2100-01", "1899-12-31"):
            self.assertFalse(c.is_by(bad), bad)

    def test_by_range(self):
        self.assertEqual(c.by_range("2027-Q2"), ("2027-04-01", "2027-06-30"))
        self.assertEqual(c.by_range("2027-H2"), ("2027-07-01", "2027-12-31"))
        self.assertEqual(c.by_range("2028-02"), ("2028-02-01", "2028-02-29"))
        self.assertEqual(c.by_range("2027"), ("2027-01-01", "2027-12-31"))

    def test_dangling_or_mismatched_links_fail(self):
        d = doc()
        d["records"][0]["plans"][0]["timeline_id"] = "missing"
        self.assertIn("not a milestone", joined(d))
        d = doc()
        d["records"][0]["capabilities"][0]["readiness_id"] = "missing"
        self.assertIn("not a record in readiness.json", joined(d))
        d = doc()
        d["sources"]["a"]["url"] = "https://example.org/other"
        self.assertIn("does not cite this record's source", joined(d))

    def test_linked_plan_date_must_contain_the_milestone_at_no_finer_precision(self):
        d = doc()
        d["records"][0]["plans"][0]["by"] = "2028"
        self.assertIn("must be 2027", joined(d))
        d = doc()
        d["records"][0]["plans"][0]["by"] = None
        self.assertIn("needs 'by'", joined(d))
        cases = {"t-day": (("2027-03-15", True), ("2027-03", True), ("2027-Q1", True), ("2027-H1", True), ("2027", True),
                           ("2027-Q2", False), ("2027-03-14", False)),
                 "t-2027": (("2027", True), ("2027-Q1", False), ("2027-H2", False), ("2027-12-31", False)),  # adds precision the source lacks
                 "t-mid": (("2027", True), ("2027-H1", False), ("2027-06", False)),
                 "t-q2": (("2027", True), ("2027-Q2", True), ("2027-H1", True), ("2027-Q1", False), ("2027-H2", False), ("2027-06-30", False)),
                 "t-q-year": (("2027", True), ("2027-Q2", False)),  # a quarter without quarter_end precision falls back to the year
                 "t-month": (("2027", True), ("2027-Q1", True), ("2027-H1", True), ("2027-03", True),
                             ("2027-03-31", False), ("2027-04", False), ("2027-Q2", False), ("2027-H2", False), ("2028", False)),
                 "t-month-dated": (("2027", False), ("2027-03", False)),  # a month milestone with a target_date is reported
                 "t-m1": (("2027-01", True), ("2027-Q1", True), ("2027-H1", True), ("2027-Q2", False), ("2027-H2", False), ("2027-1", False)),
                 "t-m6": (("2027-06", True), ("2027-Q2", True), ("2027-H1", True), ("2027-Q3", False), ("2027-H2", False)),
                 "t-m7": (("2027-07", True), ("2027-Q3", True), ("2027-H2", True), ("2027-Q2", False), ("2027-H1", False)),
                 "t-m4": (("2027-04", True), ("2027-Q2", True), ("2027-H1", True), ("2027-Q1", False)),
                 "t-m10": (("2027-10", True), ("2027-Q4", True), ("2027-H2", True), ("2027-Q3", False)),
                 "t-m-year": (("2027", True), ("2027-03", False)),  # a month on a year-precision milestone falls back to the year
                 "t-m-noyear": (("2027", False), ("2027-03", False)),  # no year: reported by the earlier no-date, no-year check
                 "t-m12": (("2027-12", True), ("2027-Q4", True), ("2027-H2", True), ("2027", True), ("2027-12-31", False), ("2027-Q3", False)),
                 "t-month-none": (("2027", False), ("2027-03", False)),  # month precision with no month is reported
                 "t-week": (("2027", False),),  # an unknown precision is reported, not matched by year
                 "t-day-undated": (("2027", True), ("2027-03", False)),  # a day milestone with no date falls back to its year
                 "t-q-dated": (("2027-Q2", True), ("2027-06-30", False), ("2027-06", False))}  # a quarter's last day stored as a date is still the quarter
        for tid, pairs in cases.items():
            for by, ok in pairs:
                d = doc()
                d["records"][0]["plans"][0].update(by=by, timeline_id=tid)
                self.assertEqual(check(d) == [], ok, (tid, by, check(d)))

    def test_month_milestone_problems_are_named(self):
        for tid, words in (("t-month-none", "no valid target_month"), ("t-month-dated", "also a target_date"), ("t-m-noyear", "no usable target date or year")):
            d = doc()
            d["records"][0]["plans"][0].update(by="2027", timeline_id=tid)
            self.assertIn(words, joined(d), tid)
            self.assertEqual(len(check(d)), 1, (tid, check(d)))  # one clear message, no follow-on noise such as "None-Q1"

    def test_fragments_when_matching_a_milestone_source(self):
        d = doc()
        d["sources"]["a"]["url"] = "https://example.org/a/#section"  # the milestone cites the page without a fragment
        self.assertEqual(check(d), [])
        links = copy.deepcopy(LINKS)
        links["timeline"]["t-2027"]["urls"] = {"https://example.org/a#first-announcement"}
        self.assertEqual(check(doc(), links), [])  # the record cites the page without a fragment
        d["sources"]["a"]["url"] = "https://example.org/a#second-announcement"
        self.assertIn("does not cite this record's source", joined(d, links))  # two announcements on one page
        d["sources"]["a"]["url"] = "https://example.org/a#first-announcement"
        self.assertEqual(check(d, links), [])
        links["timeline"]["t-2027"]["urls"] = {"https://example.org/other", "https://example.org/a#first-announcement"}
        self.assertEqual(check(d, links), [])  # a milestone citing several pages

    def test_addresses_are_compared_one_way(self):
        self.assertEqual(c.strip_fragment("https://EXAMPLE.org/a/?utm_source=x#h"), "https://example.org/a")
        self.assertEqual(c.strip_fragment("https://example.org/a?id=7&utm_medium=y"), "https://example.org/a?id=7")  # a real parameter stays
        self.assertNotEqual(c.same_address("https://example.org/a#one"), c.same_address("https://example.org/a#two"))
        self.assertEqual(c.strip_fragment("https://[bad/a#x"), "https://[bad/a")  # malformed: compared as written, no crash
        d = second(doc())
        d["sources"]["b"]["url"] = "https://Example.org/a/?utm_campaign=z"
        self.assertIn("same address", joined(d))

    def test_link_load_errors_are_reported(self):
        links = dict(LINKS, errors=["migration-timelines.json cannot be read"])
        self.assertIn("cannot be read", joined(doc(), links))

    def test_load_links_reads_dates_and_survives_a_bad_milestone(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = pathlib.Path(tmp) / "t.json"
            t.write_text(json.dumps({"sources": {"s": {"url": "https://example.org/s#x"}, "bad": "x"},
                                     "milestones": ["x", {"no": "id"}, {"id": "d", "target_date": "2027-03-15", "source_ids": ["s"]},
                                                    {"id": "y", "target_year": 2029, "source_ids": "s"}]}))
            r = pathlib.Path(tmp) / "r.json"
            r.write_text("not json")
            with mock.patch.object(c, "TIMELINES", t), mock.patch.object(c, "READINESS", r):
                links = c.load_links()
        self.assertEqual(links["timeline"]["d"], {"urls": {"https://example.org/s#x"}, "date": "2027-03-15", "year": "2027", "quarter": None, "month": None, "precision": None})
        self.assertEqual(links["timeline"]["y"], {"urls": set(), "date": None, "year": "2029", "quarter": None, "month": None, "precision": None})
        self.assertEqual(sorted(links["timeline"]), ["d", "y"])
        self.assertIn("readiness.json cannot be read", " ".join(links["errors"]))

    def test_a_milestone_without_a_date_or_year_is_reported(self):
        links = copy.deepcopy(LINKS)
        links["timeline"]["t-none"] = M(year=None, precision=None)
        d = doc()
        d["records"][0]["plans"][0]["timeline_id"] = "t-none"
        self.assertIn("no usable target date or year", joined(d, links))

    def test_load_links_reads_quarters_and_survives_wrong_types(self):
        with tempfile.TemporaryDirectory() as tmp:
            t, r = pathlib.Path(tmp) / "t.json", pathlib.Path(tmp) / "r.json"
            t.write_text(json.dumps({"sources": {"s": {"url": "https://example.org/s"}},
                                     "milestones": [{"id": "q", "target_year": 2027, "target_quarter": 2, "date_precision": "quarter_end", "source_ids": ["s"]},
                                                    {"id": "mo", "target_year": 2027, "target_month": 3, "date_precision": "month", "source_ids": ["s"]},
                                                    {"id": "mo-bad", "target_year": 2027, "target_month": 13, "date_precision": "month", "source_ids": ["s"]},
                                                    {"id": "mo-bool", "target_year": 2027, "target_month": True, "date_precision": "month", "source_ids": ["s"]},
                                                    {"id": "mo-zero", "target_year": 2027, "target_month": 0, "date_precision": "month", "source_ids": ["s"]},
                                                    {"id": "mo-float", "target_year": 2027, "target_month": 3.0, "date_precision": "month", "source_ids": ["s"]},
                                                    {"id": "b", "target_year": True, "target_quarter": 7, "source_ids": ["s"]},
                                                    {"id": "f", "target_year": 2027, "target_quarter": 1.0, "source_ids": ["s"]},
                                                    {"id": "t", "target_year": 2027, "target_quarter": True, "source_ids": ["s"]}]}))
            r.write_text(json.dumps({"records": [{"id": "r-1"}]}))
            with mock.patch.object(c, "TIMELINES", t), mock.patch.object(c, "READINESS", r):
                links = c.load_links()
            self.assertEqual(links["timeline"]["q"], {"urls": {"https://example.org/s"}, "date": None, "year": "2027", "quarter": 2, "month": None, "precision": "quarter_end"})
            self.assertEqual(links["timeline"]["mo"]["month"], 3)
            self.assertEqual({links["timeline"][k]["month"] for k in ("mo-bad", "mo-bool", "mo-zero", "mo-float")}, {None})
            self.assertEqual((links["timeline"]["b"]["year"], links["timeline"]["b"]["quarter"]), (None, None))
            self.assertEqual((links["timeline"]["f"]["quarter"], links["timeline"]["t"]["quarter"]), (None, None))
            self.assertEqual(links["readiness"], {"r-1"})
            t.write_text(json.dumps({"sources": {"s": {"url": "https://example.org/s"}},
                                     "milestones": [{"id": "n", "target_year": 2027, "date_precision": "quarter_end", "source_ids": ["s"]}]}))
            with mock.patch.object(c, "TIMELINES", t), mock.patch.object(c, "READINESS", r):
                links = c.load_links()
            lk = {"timeline": links["timeline"], "readiness": {"r-1"}, "errors": []}
            for by, ok in (("2027", True), ("2027-Q2", False)):  # quarter_end with no quarter falls back to the year
                d = doc()
                d["sources"]["a"]["url"] = "https://example.org/s"
                d["records"][0]["plans"][0].update(by=by, timeline_id="n")
                self.assertEqual(check(d, lk) == [], ok, (by, check(d, lk)))
            for timeline, readiness in (({"sources": [], "milestones": 5}, {"records": 3}), ([], [])):
                t.write_text(json.dumps(timeline))
                r.write_text(json.dumps(readiness))
                with mock.patch.object(c, "TIMELINES", t), mock.patch.object(c, "READINESS", r):
                    links = c.load_links()  # must not raise
                self.assertEqual((links["timeline"], links["readiness"]), ({}, set()))
                self.assertIn("no sources or no milestones", " ".join(links["errors"]))


class NeutralityTest(unittest.TestCase):
    def test_praise_is_rejected_but_neutral_words_pass(self):
        d = doc()
        d["records"][0]["plans"][0]["text"] = "Industry-leading key exchange"
        self.assertIn("praise", joined(d))
        d = doc()
        d["gaps"][0]["note"] = "The world's leading vendor"
        self.assertIn("praise", joined(d))
        d = doc()
        d["records"][0]["capabilities"][0]["text"] = "Shows our leadership in post-quantum work"
        self.assertIn("praise", joined(d))
        d["gaps"][0]["note"] = "The world\u2019s leading vendor"  # curly apostrophe
        self.assertIn("praise", joined(d))
        d = doc()
        d["gaps"][0]["note"] = "A seamless page"
        self.assertIn("praise", joined(d))
        for k in ("capabilities", "advice"):
            d = doc()
            d["records"][0][k][0]["text"] = "A best-in-class service"
            self.assertIn("praise", joined(d), k)
        d = doc()
        d["records"][0]["plans"][0]["text"] = "Changes leading to hybrid key exchange"
        self.assertEqual(check(d), [])  # "leading to" is not praise

    def test_gap_wording_cannot_judge_the_vendor(self):
        for note in ("Has no plan.", "Lags behind its peers.", "Lags its peers.", "Failed to publish.", "Has not published anything.",
                     "Hasn\u2019t published anything.", "No roadmap."):
            d = doc()
            d["gaps"][0]["note"] = note
            self.assertIn("judges the vendor", joined(d), note)
        d = doc()
        d["gaps"][0]["subject"] = "Silent Circle"  # a name is taken as written; the word lists check our note
        self.assertEqual(check(d), [])
        d = doc()
        d["gaps"][0]["note"] = "The page found was an explainer."
        self.assertEqual(check(d), [])
        for note in (None, " "):
            d["gaps"][0]["note"] = note
            self.assertIn("note must be non-empty text", joined(d))

    def test_gaps_need_a_recorded_sweep_and_the_page_says_what_was_swept(self):
        d = doc()
        d["sweeps"] = []
        self.assertIn("identity has not been swept", joined(d))
        self.assertIn("No function has been fully searched yet, so a vendor's absence", c.render(d))
        d = doc()
        self.assertIn("Fully searched so far: Identity providers (searches that found nothing are listed at the end). Elsewhere, a vendor's absence", c.render(d))
        d["gaps"] = []
        self.assertIn("Fully searched so far: Identity providers. Elsewhere,", c.render(d))  # no pointer to a section that isn't there
        d = doc()
        d["sweeps"].append(dict(d["sweeps"][0]))
        self.assertIn("listed as swept twice", joined(d))
        for note, msg in (("Vendor X has no roadmap.", "judges a vendor"), ("Covered the world\u2019s leading vendors.", "praise")):
            d = doc()
            d["sweeps"][0]["note"] = note
            self.assertIn(msg, joined(d), note)
        for field, bad, msg in (("function", "telepathy", "function must be one of"), ("completed_on", "2027-01-01", "is after as_of"),
                                ("completed_on", "soon", "completed_on must be"), ("note", "", "note must be non-empty")):
            d = doc()
            d["sweeps"][0][field] = bad
            self.assertIn(msg, joined(d), field)
        d = doc()
        d["sweeps"][0]["extra"] = 1
        self.assertIn("must have exactly", joined(d))

    def test_a_gap_is_not_a_recorded_publisher_and_names_compare_by_letters(self):
        d = doc()
        d["gaps"][0]["subject"] = "EXAMPLE"  # the fixture's publisher, in another case
        self.assertIn("has recorded statements", joined(d))
        d = doc()
        d["gaps"].append(dict(d["gaps"][0], subject="other"))
        self.assertIn("listed 2 times", joined(d))
        self.assertLess(c.name_key("Österreich"), c.name_key("Zed"))
        d = doc()
        d["gaps"][0]["subject"] = "Exámple"  # accents aside, the fixture's publisher
        self.assertIn("has recorded statements", joined(d))
        for byline, subject in (("Parent (Product Team)", "Product Team"), ("Parent (Product Team)", "parent"), ("Root Program", "root program"),
                                ("Parent (Product Team)", "Parent (Product Team)")):
            d = doc()
            d["sources"]["a"]["publisher"] = byline
            d["gaps"][0]["subject"] = subject
            self.assertIn("has recorded statements", joined(d), (byline, subject))

    def test_gap_rules(self):
        d = doc()
        d["gaps"][0]["functions"] = ["identity", "identity"]
        self.assertIn("distinct", joined(d))
        d = doc()
        d["gaps"][0]["searched_on"] = "2027-01-01"
        self.assertIn("after as_of", joined(d))


class SupersessionTest(unittest.TestCase):
    def test_superseded_status_must_match(self):
        d = second(doc(), supersedes="ex-1")
        self.assertIn("revision_status", joined(d))  # ex-1 must be marked superseded
        d["records"][0]["revision_status"] = "superseded"
        self.assertEqual(check(d), [])
        d["records"][1]["publisher"] = "Someone else"
        self.assertIn("different publisher", joined(d))

    def test_self_missing_double_and_loop(self):
        self.assertIn("not another record", joined(doc(supersedes="ex-1")))
        self.assertIn("not another record", joined(doc(supersedes="nope")))
        d = second(doc(revision_status="superseded"), supersedes="ex-1")
        d["sources"]["c"] = dict(d["sources"]["a"], url="https://example.org/c")
        third = dict(copy.deepcopy(d["records"][1]), id="ex-3", source="c", supersedes="ex-1")
        d["records"].append(third)
        self.assertIn("superseded by both", joined(d))
        d = second(doc(revision_status="superseded", supersedes="ex-2"), revision_status="superseded", supersedes="ex-1")
        d["records"][0]["plans"][0]["timeline_id"] = None
        self.assertIn("loops", joined(d))

    def test_cannot_supersede_a_newer_publication(self):
        d = second(doc(revision_status="superseded"), supersedes="ex-1")
        d["sources"]["b"]["published"] = "2026-11-01"
        self.assertIn("published later", joined(d))


class RenderTest(unittest.TestCase):
    def setUp(self):
        d = second(doc(), rid="aa-1", publisher="Aardvark")
        d = second(d, rid="zz-1", publisher="Zed")
        d["sources"]["b"]["published"] = d["sources"]["a"]["published"]  # same day as ex-1
        d["records"][2]["source"] = "c"
        d["sources"]["c"] = dict(d["sources"]["a"], url="https://example.org/c", published="2026-12-20", date_note="A note.")
        self.doc = d
        self.assertEqual(check(d), [])

    def test_attribution_alphabetical_order_and_gap_wording(self):
        page = c.render(self.doc)
        self.assertIn("per the publisher", page)
        self.assertLess(page.index("| Aardvark |"), page.index("| Example |"))
        self.assertLess(page.index("| Example |"), page.index("| Zed |"))
        self.assertIn("not about the organization's plans", page)
        self.assertIn("*A note.*", page)
        headings = [l[3:] for l in page.split(c.BEGIN)[1].splitlines() if l.startswith("## ")]
        self.assertTrue(set(headings) <= set(c.FUNCTIONS.values()) | {"All statements by date", "Not found in this pass"}, headings)

    def test_summary_counts(self):
        d = copy.deepcopy(self.doc)
        d["records"][0]["revision_status"] = "superseded"
        d["records"][1]["supersedes"] = "ex-1"
        d["records"][1]["publisher"] = "Example"
        d["sources"]["b"]["published"] = "2026-12-10"
        self.assertEqual(check(d), [])
        self.assertIn("3 statements (2 current), 1 recorded gap.", c.render(d))
        d["gaps"] = []
        self.assertIn("3 statements (2 current), 0 recorded gaps.", c.render(d))

    def test_by_date_is_newest_first_and_alphabetical_on_ties(self):
        dated = c.render(self.doc).split("## All statements by date")[1]
        self.assertLess(dated.index("Zed"), dated.index("Aardvark"))      # newer first
        self.assertLess(dated.index("Aardvark"), dated.index("Example"))  # same day: alphabetical
        d = copy.deepcopy(self.doc)
        d["sources"]["c"]["published"] = "2026-12"  # month only: sorts by its last day, above days earlier in the month
        self.assertEqual(check(d), [])
        dated = c.render(d).split("## All statements by date")[1]
        self.assertLess(dated.index("Zed"), dated.index("Aardvark"))

    def test_superseded_records_leave_the_tables_but_stay_by_date(self):
        d = copy.deepcopy(self.doc)
        d["records"][1].update(supersedes="ex-1", publisher="Example")
        d["records"][0]["revision_status"] = "superseded"
        d["sources"]["b"]["published"] = "2026-12-10"
        self.assertEqual(check(d), [])
        page = c.render(d)
        tables, dated = page.split("## All statements by date")
        self.assertNotIn("Finish key exchange", tables)  # ex-1's plan
        self.assertIn("Finish key exchange", c.render(self.doc))
        self.assertIn("superseded by `aa-1`", dated)

    def test_p256_note_once_in_the_introduction_and_empty_functions(self):
        d = copy.deepcopy(self.doc)
        d["records"][0]["functions"] = ["root_program"]
        page = c.render(d)
        self.assertEqual(page.count(c.P256_NOTE), 1)
        self.assertLess(page.index(c.P256_NOTE), page.index("## "))  # before any function heading, so it applies to all alike
        self.assertIn("root program's requirements apply as the program writes them", page)
        self.assertIn("a vendor's absence from a table says nothing about whether it has published a statement or has a plan", page)
        self.assertNotIn("## Messaging", page)

    def test_markdown_in_text_cannot_break_the_table(self):
        d = doc()
        d["records"][0]["plans"][0]["text"] = "Pipe | inside"
        d["records"][0]["advice"][0]["text"] = "Line one\nline two"
        page = c.render(d)
        self.assertIn("Pipe \\| inside", page)
        d["records"][0]["capabilities"][0]["text"] = "~25% of ~330 CAs"
        self.assertIn("\\~25% of \\~330 CAs", c.render(d))
        self.assertIn("Line one line two", page)
        row = [l for l in page.splitlines() if l.startswith("| Example |")][0]
        self.assertEqual(row.count(" | "), 4)  # still five cells
        d["records"][0]["capabilities"][0]["text"] = "Hybrid key exchange on *.example.com and *.example.net, and snake_case_names"
        page = c.render(d)
        self.assertIn("\\*.example.com and \\*.example.net, and snake\\_case\\_names", page)
        d["sources"]["a"].update(label="A `tick [and] <b>bold</b>", date_note="Note with *stars*")
        d["records"][0]["publisher"] = "Pub_lisher"
        page = c.render(d)
        self.assertIn("[A \\`tick \\[and\\] &lt;b>bold&lt;/b>](<https://example.org/a>)", page)
        self.assertIn("*Note with \\*stars\\**", page)
        self.assertIn("| Pub\\_lisher |", page)
        d["records"][0]["plans"][0]["text"] = "Back\\| slash and back\\*star"
        row = [l for l in c.render(d).splitlines() if l.startswith("| Pub\\_lisher |")][0]
        self.assertEqual(row.count(" | "), 4)  # a backslash before a pipe can't merge cells
        self.assertIn("Back\\\\\\| slash and back\\\\\\*star", row)
        d["gaps"][0].update(subject="Gap_subject", note="A *note*")
        self.assertIn("- Gap\\_subject (Identity providers), searched 2026-12-22: A \\*note\\*", c.render(d))

    def test_dates_lead_items_and_links_and_audiences_show(self):
        d = doc()
        d["records"][0]["advice"][0].update(by="2027-03-15", audience="site_operators")
        page = c.render(d)
        self.assertIn("**2027:** Finish key exchange · `t-2027`", page)
        self.assertIn("Hybrid TLS · `r-1`", page)
        self.assertIn("**2027-03-15:** Use TLS 1.3 *(site operators)*", page)

    def test_empty_columns_say_whether_they_were_read(self):
        page = c.render(doc(advice=[]))
        self.assertIn("None in this statement", page)
        page = c.render(doc(coverage="plans_only", capabilities=[], advice=[]))
        self.assertIn(c.COVERAGE["plans_only"], page)
        row = [l for l in page.splitlines() if l.startswith("| Example |")][0]
        self.assertTrue(row.endswith("| — | — |"), row)
        self.assertNotIn("None in this statement", row)

    def test_pointer_rows_carry_no_notes_and_full_rows_keep_dates_first(self):
        d = doc(functions=["hsm", "cloud"], coverage="plans_only", capabilities=[], advice=[])
        d["sources"]["a"]["date_note"] = "A note."
        page = c.render(d)
        hsm = page.split("## HSMs and key management")[1].split("## ")[0]
        self.assertEqual(page.count("*A note.*"), 1)
        self.assertNotIn("A note.", hsm)
        self.assertNotIn(c.COVERAGE["plans_only"], hsm)
        d = doc(functions=["hsm", "cloud"])
        d["records"][0]["advice"][0]["by"] = "2027-03-15"
        cloud = c.render(d).split("## Cloud platforms")[1].split("## ")[0]
        self.assertIn("**2027-03-15:** Use TLS 1.3", cloud)

    def test_a_record_with_several_functions_appears_in_full_once(self):
        d = doc(functions=["hsm", "cloud"])  # page order puts Cloud platforms first, whatever the record's order
        page = c.render(d)
        self.assertEqual(page.count("Finish key exchange"), 1)
        cloud, hsm = page.split("## Cloud platforms")[1].split("## HSMs and key management")
        self.assertIn("Finish key exchange", cloud)
        self.assertIn("Full entry under [Cloud platforms](#cloud-platforms)", hsm)
        pointer = [l for l in hsm.splitlines() if l.startswith("| Example |")][0]
        cells = [x.strip() for x in pointer.strip().strip("|").split("|")]
        self.assertEqual(len(cells), 5)
        self.assertEqual(cells[3:], ["", ""])
        self.assertEqual(c.anchor("HSMs and key management"), "hsms-and-key-management")
        for key, title in c.FUNCTIONS.items():  # every pointer link lands on a heading the page renders
            d = doc(functions=["root_program", key] if key != "root_program" else ["root_program", "cloud"])
            page = c.render(d)
            first = c.FUNCTIONS["root_program"]
            self.assertIn(f"## {first}", page)
            self.assertIn(f"Full entry under [{first}](#{c.anchor(first)})", page)
            self.assertIn(f"## {title}", page)
            self.assertRegex(c.anchor(title), r"^[a-z0-9-]+$")
        self.assertEqual(c.anchor("Root programs, & trust stores"), "root-programs--trust-stores")

    def test_gaps_are_alphabetical_and_undated_sources_listed(self):
        d = copy.deepcopy(self.doc)
        d["gaps"] = [dict(d["gaps"][0], subject=s) for s in ("beta", "Alpha")]
        d["sources"]["c"]["published"] = None
        page = c.render(d)
        self.assertLess(page.index("- Alpha"), page.index("- beta"))
        d["gaps"][0]["functions"] = ["hsm", "cloud"]
        self.assertIn("(Cloud platforms; HSMs and key management)", c.render(d))  # page order, whatever the record's order
        self.assertIn("- undated · Zed", page)
        self.assertIn("date not established", page)


class MainTest(unittest.TestCase):
    def run_main(self, data, page, argv=()):
        with tempfile.TemporaryDirectory() as tmp:
            dp, ip = pathlib.Path(tmp) / "s.json", pathlib.Path(tmp) / "i.md"
            dp.write_text(data if isinstance(data, str) else json.dumps(data))
            if page is not None:
                ip.write_text(page)
            out = io.StringIO()
            with mock.patch.object(c, "DATA", dp), mock.patch.object(c, "INDEX", ip), \
                    mock.patch.object(c, "load_links", lambda: LINKS), contextlib.redirect_stdout(out):
                code = c.main(list(argv))
            return code, out.getvalue(), ip.read_text() if ip.exists() else None

    def test_exit_codes_markers_and_write(self):
        stub = f"# x\n\n{c.BEGIN}\n{c.END}\n"
        code, out, _ = self.run_main("{", stub)
        self.assertEqual(code, 1)
        self.assertIn("cannot be read as JSON", out)
        code, out, _ = self.run_main(doc(), stub)
        self.assertEqual(code, 1)
        self.assertIn("out of date", out)
        code, out, page = self.run_main(doc(), stub, ["--write"])
        self.assertEqual(code, 0)
        self.assertIn("rewritten", out)
        self.assertEqual(self.run_main(doc(), page)[0], 0)
        code, out, _ = self.run_main([doc()], stub)  # a top-level list is reported, not a crash
        self.assertEqual(code, 1)
        code, out, _ = self.run_main(doc(), f"# x\n\n{c.END}\n{c.BEGIN}\n", ["--write"])  # markers in the wrong order
        self.assertEqual(code, 1)
        code, out, _ = self.run_main(doc(), "# no markers\n")
        self.assertEqual(code, 1)
        self.assertIn("needs exactly one", out)
        code, out, _ = self.run_main(doc(), stub + stub)
        self.assertEqual(code, 1)
        self.assertEqual(self.run_main(doc(), None)[0], 1)
        code, out, page = self.run_main(doc(reviewed_on="bad"), stub, ["--write"])
        self.assertEqual(code, 1)
        self.assertIn("reviewed_on", out)
        self.assertEqual(page, stub)  # a document with problems is never written out


if __name__ == "__main__":
    unittest.main()
