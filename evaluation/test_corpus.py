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
MANIFEST = json.loads((HERE / "manifest.json").read_text(encoding="utf-8"))
COMMITTED_SETS = ("dev", "regression")
RESERVED_DOMAINS = ("example.com", "example.org", "example.net")
RFC5737 = [ipaddress.ip_network(n) for n in ("192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24")]


def all_cases():
    return [(s, c) for s in COMMITTED_SETS for c in harness.list_cases(s)]


class CorpusTests(unittest.TestCase):
    def test_every_case_loads(self):
        cases = all_cases()
        self.assertGreaterEqual(len([c for s, c in cases if s == "dev"]), 35)
        for s, c in cases:
            with self.subTest(case=c):
                harness.load_case(s, c)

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

    def test_regression_carries_x1_to_x5(self):
        sources = {s for e in MANIFEST["cases"].values() for s in e["sources"]}
        for x in ("X1", "X2", "X3", "X4", "X5"):
            self.assertIn("regression:" + x, sources)

    def test_only_reserved_identifiers(self):
        for s, c in all_cases():
            inp, _ = harness.load_case(s, c)
            text = "\n".join(t["text"] for t in inp["turns"])
            with self.subTest(case=c):
                for m in harness.EMAIL.finditer(text):
                    self.fail("email address in %s: %s" % (c, m.group(0)))
                for host in re.findall(r"\b(?:[a-z0-9-]+\.)+[a-z]{2,}\b", text.lower()):
                    if re.fullmatch(r"[a-z0-9-]+\.(conf|json|txt|md|log|py|sh)", host):
                        continue
                    self.assertTrue(any(host == d or host.endswith("." + d) for d in RESERVED_DOMAINS),
                                    "non-reserved host %s in %s" % (host, c))
                for ip in re.findall(r"\b\d{1,3}(?:\.\d{1,3}){3}\b", text):
                    addr = ipaddress.ip_address(ip)
                    self.assertTrue(any(addr in n for n in RFC5737) or addr.is_private,
                                    "non-reserved address %s in %s" % (ip, c))

    def test_follow_up_events_have_questions(self):
        for s, c in all_cases():
            inp, grd = harness.load_case(s, c)
            for t in inp["turns"]:
                if t.get("requires_event"):
                    self.assertTrue(grd["events"][t["requires_event"]].strip())


if __name__ == "__main__":
    unittest.main()
