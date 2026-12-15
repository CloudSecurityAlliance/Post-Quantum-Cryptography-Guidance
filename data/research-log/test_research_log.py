# SPDX-License-Identifier: MIT
import copy, json, pathlib, tempfile, unittest
import check_research_log as c

HERE = pathlib.Path(__file__).resolve().parent
LOG = json.loads((HERE / "sources.json").read_text())


class ResearchLogTest(unittest.TestCase):
    def test_repository_log_is_clean(self):
        self.assertEqual(c.check(LOG), [])

    def test_unlogged_link_and_stale_record_are_both_reported(self):
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            (root / "note.md").write_text("[a](https://example.org/a) [own](https://github.com/CloudSecurityAlliance/x)\n")
            rec = {"id": "b", "kind": "blog", "title": "B", "url": "https://example.org/b", "published": None,
                   "research_date": "2026-12-14", "access": "full", "used_in": ["note.md"], "findings": []}
            errs = c.check({"notes": {"note.md": ""}, "records": [rec]}, root)
            self.assertTrue(any("links https://example.org/a" in e for e in errs))
            self.assertTrue(any("doesn't link https://example.org/b" in e for e in errs))
            self.assertFalse(any("github.com" in e for e in errs))

    def test_bad_records_are_reported(self):
        log = copy.deepcopy(LOG)
        r = log["records"][0]
        log["records"].append(dict(r))
        r["kind"], r["published"], r["url"] = "tweet", "Dec 2026", "http://x"
        r.pop("findings")
        errs = " ".join(c.check(log))
        for want in ("duplicate id", "unknown kind", "isn't YYYY", "must be https", "missing findings"):
            self.assertIn(want, errs)


if __name__ == "__main__":
    unittest.main()
