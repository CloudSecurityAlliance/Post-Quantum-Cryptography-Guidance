# SPDX-License-Identifier: MIT
"""Tests for the summary view: what it may and may not claim."""
import json, pathlib, subprocess, sys, unittest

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
        r, _ = rows(rec(id="a", release="1", available_from="2025-01-01", documented_state="opt_in", mechanisms=["X25519MLKEM768"]),
                    rec(id="b", release="2", available_from="2026-01-01", documented_state="default", mechanisms=["SecP256r1MLKEM768"]))
        cells = r[0].split(" | ")
        self.assertEqual((len(r), cells[4], cells[5]), (1, "1 (2025-01-01): opt-in, X25519MLKEM768", "2 (2026-01-01): default, SecP256r1MLKEM768"))

    def test_a_method_outside_nist_standards_gets_its_own_marked_row(self):
        r, _ = rows(rec(id="a", release="1", available_from="2023-01-01", documented_state="default", algorithms=["Streamlined NTRU Prime"]),
                    rec(id="b", release="2", available_from="2025-01-01", documented_state="default"))
        marked = {x.split(" | ")[4].split(" ")[0]: "not a NIST standard" in x for x in r}
        self.assertEqual(marked, {"1": True, "2": False})

    def test_one_release_with_both_kinds_keeps_them_apart(self):
        r, _ = rows(rec(id="a", release="1", available_from="2025-01-01", documented_state="default", algorithms=["Streamlined NTRU Prime", "ML-KEM"],
                        mechanisms=["sntrup761x25519-sha512", "mlkem768x25519-sha256"]))
        for x in r:
            self.assertEqual("not a NIST standard" in x, "sntrup761" in x)
            self.assertNotEqual("mlkem768" in x, "sntrup761" in x)

    def test_every_algorithm_keeps_its_own_row(self):
        k = dict(function="signature", stack_depth="algorithm", documented_state="available")
        r, _ = rows(rec(id="a", release="1", available_from="2024-01-01", algorithms=["XMSS"], **k),
                    rec(id="b", release="2", available_from=None, date_basis=None, algorithms=["ML-DSA"], **k),
                    rec(id="c", release="3", available_from="2026-01-01", algorithms=["SLH-DSA"], **k))
        self.assertEqual(sorted(x.split(" | ")[3] for x in r), ["ML-DSA", "SLH-DSA", "XMSS"])

    def test_conditions_are_shown(self):
        r, _ = rows(rec(id="a", release="1", available_from="2025-01-01", documented_state="default", conditions="Use 1.2 or later. The peer must support it."))
        self.assertEqual(r[0].split(" | ")[6], "Use 1.2 or later.")

    def test_a_required_update_is_shown(self):
        r, _ = rows(rec(id="a", release="24H2", patch="KB1", available_from="2025-01-01", documented_state="available"))
        self.assertEqual(r[0].split(" | ")[4], "24H2, KB1 (2025-01-01): available")

    def test_conditions_of_two_releases_name_their_release(self):
        r, _ = rows(rec(id="a", release="1", available_from="2025-01-01", documented_state="opt_in", conditions="Set a policy."),
                    rec(id="b", release="2", available_from="2025-01-01", documented_state="default", conditions=None))
        self.assertEqual(r[0].split(" | ")[6], "1, opt-in: Set a policy. / 2, default: none recorded")

    def test_every_current_supporting_algorithm_is_on_the_page(self):
        page = (cr.HERE / "summary.md").read_text(encoding="utf-8").split("\n")
        for x in DOC["records"]:
            if x["category"] == "hardware" or x["revision_status"] != "current" or x["documented_state"] not in cr.SUPPORTING:
                continue
            for a in x["algorithms"]:
                want = [cr.cell(x["product"]), cr.LABEL[x["function"]], cr.cell(cr.reach(x)), cr.NOT_STANDARD.get(a, a)]
                self.assertTrue(any(line[2:].split(" | ")[:4] == want for line in page), (x["id"], a))

    def test_older_releases_default_to_not_checked(self):
        r = rec(id="a", category="library", release="1", available_from=None, date_basis=None, documented_state="default")
        page = lambda **k: next(x for x in cr.summary({"as_of": "2026-12-31", "sources": DOC["sources"], "records": [r], **k}).split("\n") if x.startswith("| P "))
        self.assertTrue(page().endswith(" | not checked |"))
        self.assertTrue(page(release_lines={"P": "0.9 checked"}).endswith(" | 0.9 checked |"))
        self.assertIn(" | in that release | ", page())  # undated: "from that release" would claim a first version

    def test_release_lines_name_real_products(self):
        self.assertTrue(any("release_lines" in b for b in cr.problems({**DOC, "release_lines": {"No such product": "x"}})))

    def test_a_malformed_product_is_reported_not_crashed_on(self):
        lib = next(r for r in DOC["records"] if r["category"] == "library")
        self.assertTrue(any("product" in b and "text" in b for b in cr.problems({**DOC, "release_lines": {}, "records": [{**lib, "product": []}]})))

    def test_a_first_version_that_is_not_established_is_said_on_the_page(self):
        said = "The first version that behaves this way was not established"
        self.assertEqual([x["id"] for x in DOC["records"] if said in (x["limitations"] or "") and x["revision_status"] == "current" and said not in (x["conditions"] or "")], [])

    def test_an_unknown_gives_its_reason(self):
        _, page = rows(rec(id="a", release="1", available_from=None, date_basis=None, documented_state="unknown", conditions=None, limitations="Backports not checked."))
        self.assertIn("ML-KEM: unknown. Backports not checked. Sources: [", page)

    def test_plain_parameter_sets_are_not_called_hybrid(self):
        # IKEv2 adds plain ML-KEM as a second exchange, so protocol records can be hybrid without a combined name.
        plain = cr.re.compile(r"(ML-KEM|ML-DSA|SLH-DSA)-[A-Z0-9-]+")
        self.assertEqual([x["id"] for x in DOC["records"] if x["hybrid"] and x["stack_depth"] != "protocol" and x["mechanisms"] and all(plain.fullmatch(m) for m in x["mechanisms"])], [])

    def test_every_named_mechanism_has_a_family(self):
        self.assertEqual([m for x in DOC["records"] for m in x["mechanisms"] if not cr.family(m)], [])

    def test_the_generated_pages_are_current(self):
        done = subprocess.run([sys.executable, "-I", str(cr.HERE / "check_readiness.py")], capture_output=True, text=True, timeout=60)
        self.assertEqual(done.returncode, 0, done.stdout)

    def test_a_preview_does_not_hide_a_supported_release(self):
        old, new = (rec(id="a", release="1", available_from="2025-01-01", documented_state="preview"),
                    rec(id="b", release="2", available_from="2026-01-01", documented_state="available"))
        self.assertIn("| 2 (2026-01-01): available |", rows(old, new)[0][0])
        self.assertIn("| 1 (2025-01-01): preview |", rows(old)[0][0])

    def test_an_undated_release_comes_after_a_dated_one_and_says_so(self):
        k = dict(documented_state="available", mechanisms=[])
        old, new = rec(id="a", release="1", available_from="2025-01-01", **k), rec(id="b", release="2", available_from=None, date_basis=None, **k)
        self.assertEqual(rows(new, old)[0][0].split(" | ")[4], "1 (2025-01-01): available; 2 (order unknown): available")
        self.assertEqual(rows(new)[0][0].split(" | ")[4], "2 (not dated): available")

    def test_an_unnamed_preview_is_hidden_only_by_a_supported_release(self):
        old = rec(id="a", release="1", available_from="2025-01-01", documented_state="preview", algorithms=[])
        new = rec(id="b", release="2", available_from="2026-01-01", documented_state="available")
        self.assertEqual([x.split(" | ")[3] for x in rows(old)[0]], ["not named"])
        self.assertEqual([x.split(" | ")[3] for x in rows(old, new)[0]], ["ML-KEM"])

    def test_superseded_records_are_left_out(self):
        r, _ = rows(rec(id="a", release="1", available_from="2023-01-01", documented_state="default", revision_status="superseded"))
        self.assertEqual(r, [])

    def test_unsupported_and_unknown_are_listed_not_tabulated(self):
        r, page = rows(rec(id="a", release="1", available_from=None, date_basis=None, documented_state="not_supported", conditions="Only a forum reply."))
        self.assertEqual(r, [])
        self.assertIn("- P 1, key establishment, TLS, ML-KEM: not supported. Only a forum reply. Sources: [", page)

    def test_only_module_certificates_are_linked(self):
        r, _ = rows(rec(id="a", release="1", available_from="2025-01-01", documented_state="available", stack_depth="algorithm",
                        validation="NIST CMVP certificates 5298, 5314 and 5595 (x, listed 2026-11-19) list ML-KEM. CAVP A5805."))
        self.assertEqual(r[0].count("/certificate/"), 3)
        self.assertNotIn("/certificate/2026", r[0])

    def test_linked_certificates_list_the_algorithm(self):
        nist = json.loads((cr.HERE.parent / "validations" / "cmvp-pqc.json").read_text(encoding="utf-8"))
        module = {str(m["cert"]): m for m in nist["modules"]}
        have = {str(m["cert"]): " ".join(m["algorithms"]) for m in nist["modules"]}
        seen = 0
        for r in DOC["records"]:
            for group in cr.re.findall(r"CMVP certificates? ([\d, and]+)", r["validation"] or ""):
                self.assertEqual(len(cr.re.findall(r"\d+", group)), len(set(cr.re.findall(r"\b[45]\d{3}\b", r["validation"]))), r["id"])
                for cert in cr.re.findall(r"\d+", group):
                    seen += 1
                    self.assertEqual(module[cert]["status"], "Active", cert)
                    for a in r["algorithms"]:
                        self.assertIn(a, have[cert], f"{r['id']}: certificate {cert}")
                dates = list(cr.re.findall(r"\d{4}-\d\d-\d\d", r["validation"].split("NIST data as of")[0]))
                listed = [module[c]["listed_date"] for c in cr.re.findall(r"\d+", group)]
                if len(dates) == len(listed):
                    self.assertEqual(dates, listed, r["id"])  # one date each, in the same order
                else:
                    self.assertLessEqual(set(dates), set(listed), r["id"])
                self.assertIn("NIST data as of " + nist["pulled_on"], r["validation"])
        self.assertGreater(seen, 0)
        self.assertIn("NIST data as of " + nist["pulled_on"], (cr.HERE / "summary.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
