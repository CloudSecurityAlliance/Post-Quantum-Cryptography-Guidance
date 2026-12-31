# SPDX-License-Identifier: MIT
"""Tests for the summary view: what it may and may not claim."""
import json, pathlib, sys, unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import check_readiness as cr

DOC = json.loads(cr.DATA.read_text(encoding="utf-8"))
BASE = next(r for r in DOC["records"] if r["category"] == "operating_system")


def rec(**k):
    return {**BASE, "vendor": "V", "product": "P", "function": "key_establishment", "stack_depth": "protocol", "protocol": "TLS",
            "algorithms": ["ML-KEM"], "mechanisms": [], "validation": None, "revision_status": "current", "date_basis": "release", **k}


def rows(*recs):
    page = cr.summary({"as_of": "2026-12-31", "sources": DOC["sources"], "records": list(recs)})
    return [x for x in page.split("\n") if x.startswith("| P ")], page


class Summary(unittest.TestCase):
    def test_default_is_not_dated_from_an_earlier_opt_in(self):
        r, _ = rows(rec(id="a", release="1", available_from="2025-01-01", documented_state="opt_in"),
                    rec(id="b", release="2", available_from="2026-01-01", documented_state="default"))
        cells = r[0].split(" | ")
        self.assertEqual((len(r), cells[3], cells[4]), (1, "1 (2025-01-01): opt-in", "2 (2026-01-01): default"))

    def test_a_method_outside_nist_standards_gets_its_own_marked_row(self):
        r, _ = rows(rec(id="a", release="1", available_from="2023-01-01", documented_state="default", algorithms=["Streamlined NTRU Prime"]),
                    rec(id="b", release="2", available_from="2025-01-01", documented_state="default"))
        self.assertEqual([("not a NIST standard" in x) for x in sorted(r)].count(True), 1)
        self.assertEqual(len(r), 2)

    def test_a_preview_does_not_hide_a_supported_release(self):
        old, new = (rec(id="a", release="1", available_from="2025-01-01", documented_state="preview"),
                    rec(id="b", release="2", available_from="2026-01-01", documented_state="available"))
        self.assertIn("| 2 (2026-01-01): available |", rows(old, new)[0][0])
        self.assertIn("| 1 (2025-01-01): preview |", rows(old)[0][0])

    def test_superseded_records_are_left_out(self):
        r, _ = rows(rec(id="a", release="1", available_from="2023-01-01", documented_state="default", revision_status="superseded"))
        self.assertEqual(r, [])

    def test_unsupported_and_unknown_are_listed_not_tabulated(self):
        r, page = rows(rec(id="a", release="1", available_from=None, date_basis=None, documented_state="not_supported"))
        self.assertEqual(r, [])
        self.assertIn("- P 1, key establishment, TLS: not supported", page)

    def test_only_module_certificates_are_linked(self):
        r, _ = rows(rec(id="a", release="1", available_from="2025-01-01", documented_state="available", stack_depth="algorithm",
                        validation="NIST CMVP certificates 5298, 5314 and 5595 (x, listed 2026-11-19) list ML-KEM. CAVP A5805."))
        self.assertEqual(r[0].count("/certificate/"), 3)
        self.assertNotIn("/certificate/2026", r[0])

    def test_linked_certificates_list_the_algorithm(self):
        nist = json.loads((cr.HERE.parent / "validations" / "cmvp-pqc.json").read_text(encoding="utf-8"))
        have = {str(m["cert"]): " ".join(m["algorithms"]) for m in nist["modules"]}
        seen = 0
        for r in DOC["records"]:
            for group in cr.re.findall(r"CMVP certificates? ([\d, and]+)", r["validation"] or ""):
                self.assertEqual(len(cr.re.findall(r"\d+", group)), len(set(cr.re.findall(r"\b[45]\d{3}\b", r["validation"]))), r["id"])
                for cert in cr.re.findall(r"\d+", group):
                    seen += 1
                    for a in r["algorithms"]:
                        self.assertIn(a, have[cert], f"{r['id']}: certificate {cert}")
        self.assertGreater(seen, 0)


if __name__ == "__main__":
    unittest.main()
