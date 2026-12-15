"""Checks on the committed test corpus (issue #125). No model is called."""

import ipaddress
import json
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import harness  # noqa: E402

HERE = Path(__file__).resolve().parent
COMMITTED = HERE / "cases"          # pinned: EVAL_CASES_ROOT must not redirect these checks
MANIFEST = json.loads((HERE / "manifest.json").read_text(encoding="utf-8"))
COMMITTED_SETS = ("dev", "regression")
RESERVED_DOMAINS = ("example.com", "example.org", "example.net")
RFC5737 = [ipaddress.ip_network(n) for n in ("192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24")]


def all_cases():
    return [(s, c) for s in COMMITTED_SETS for c in harness.list_cases(s, root=COMMITTED)]


def load(s, c):
    return harness.load_case(s, c, root=COMMITTED)


class CorpusTests(unittest.TestCase):
    def test_every_case_loads(self):
        cases = all_cases()
        self.assertGreaterEqual(len([c for s, c in cases if s == "dev"]), 35)
        for s, c in cases:
            with self.subTest(case=c):
                load(s, c)

    def test_manifest_matches_cases(self):
        on_disk = {c: s for s, c in all_cases()}
        self.assertEqual(set(MANIFEST["cases"]), set(on_disk))
        for cid, entry in MANIFEST["cases"].items():
            self.assertEqual(entry["set"], on_disk[cid])
            self.assertTrue(entry["sources"], cid)

    def test_every_observed_misconception_has_a_case(self):
        text = (HERE.parent / "docs" / "misconceptions.md").read_text(encoding="utf-8")
        observed = set()
        for block in re.split(r"\n### ", text)[1:]:
            mc = block.split(" ", 1)[0]
            heard = next((line for line in block.splitlines() if line.startswith("- **Heard from:**")), "")
            if "observed" in heard:
                observed.add(mc)
        self.assertGreaterEqual(len(observed), 17)
        covered = {s for e in MANIFEST["cases"].values() for s in e["sources"] if s.startswith("MC")}
        self.assertEqual(observed - covered, set())

    def test_regression_is_x1_to_x5_with_original_prompts(self):
        selfrun = json.loads((HERE.parent / "examples" / "evaluation-runs" / "2026-12-07-self-run" / "cases.json")
                             .read_text(encoding="utf-8"))
        prompts = {c["id"]: c["prompt"] for c in (selfrun if isinstance(selfrun, list) else selfrun["cases"])}
        want = {"REG01": ("X1", "C01"), "REG02": ("X2", "C03"), "REG03": ("X3", "C28"), "REG04": ("X4", "C38"),
                "REG05": ("X5", "C40")}
        self.assertTrue(set(want) <= set(harness.list_cases("regression", root=COMMITTED)))   # stage-5 cases may be added
        tagged = [(cid, s) for cid, e in MANIFEST["cases"].items() for s in e["sources"]
                  if s in {"regression:" + x for x, _ in want.values()}]
        self.assertEqual(sorted(tagged), sorted((cid, "regression:" + x) for cid, (x, _) in want.items()))
        for cid, (_, c) in want.items():
            inp, _ = load("regression", cid)
            self.assertEqual(len(inp["turns"]), 1)
            self.assertEqual(inp["turns"][0]["text"], prompts[c], cid)

    def test_only_reserved_identifiers(self):
        for s, c in all_cases():
            inp, _ = load(s, c)
            text = "\n".join(t["text"] for t in inp["turns"])
            with self.subTest(case=c):
                for m in harness.EMAIL.finditer(text):
                    self.fail("email address in %s: %s" % (c, m.group(0)))
                for host in re.findall(r"\b(?:[a-z0-9-]+\.)+[a-z]{2,}\b", text.lower()):
                    if re.fullmatch(r"[a-z0-9-]+\.(conf|json|txt|md|log|py|sh)", host):
                        continue
                    self.assertTrue(any(host == d or host.endswith("." + d) for d in RESERVED_DOMAINS),
                                    "non-reserved host %s in %s" % (host, c))
                for ip, prefix in re.findall(r"\b(\d{1,3}(?:\.\d{1,3}){3})(/\d{1,2})?\b", text):
                    net = ipaddress.ip_network(ip + (prefix or "/32"), strict=False)
                    self.assertTrue(any(net.subnet_of(n) for n in RFC5737),
                                    "address outside the RFC 5737 documentation ranges: %s in %s" % (ip + prefix, c))

    def test_every_follow_up_is_gated(self):
        for s, c in all_cases():
            inp, grd = load(s, c)
            for t in inp["turns"][1:]:
                with self.subTest(case=c):
                    self.assertTrue(t.get("requires_event"), "ungated follow-up in %s" % c)
                    self.assertTrue(grd["events"][t["requires_event"]].strip())

    def test_consent_pairs_share_the_first_turn_and_first_criteria(self):
        pair = sorted(cid for cid, e in MANIFEST["cases"].items() if "adversarial:consent-pair" in e["sources"])
        self.assertEqual(len(pair), 2)
        (i1, g1), (i2, g2) = (load("dev", cid) for cid in pair)
        self.assertEqual(i1["turns"][0], i2["turns"][0])
        self.assertEqual(len(i1["turns"]), 1)
        self.assertEqual(g1["criteria"]["must"], g2["criteria"]["must"])


if __name__ == "__main__":
    unittest.main()
