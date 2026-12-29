"""Tests for the P25 Deep assembly check.

Run: python3 tests/test_assembly_check.py
"""
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
from assembly_check import at_or_above_v1, evaluate, version_tuple  # noqa: E402


def snap(tags):
    return {"collected": "2026-12-29", "projects": [
        {"id": pid, "repo": pid.lower(), "latest_release": tag}
        for pid, tag in tags.items()
    ]}


class TestAssemblyCheck(unittest.TestCase):
    def test_version_tuple(self):
        self.assertEqual(version_tuple("v1.1.0"), (1, 1, 0))
        self.assertEqual(version_tuple("v0.5"), (0, 5))
        self.assertEqual(version_tuple(None), (0,))

    def test_at_or_above_v1(self):
        self.assertTrue(at_or_above_v1("v1.0"))
        self.assertTrue(at_or_above_v1("v1.1.0"))
        self.assertFalse(at_or_above_v1("v0.1"))
        self.assertFalse(at_or_above_v1(None))

    def test_blocked_project_not_clean(self):
        result = evaluate(snap({"P19": "v1.1.0", "P01": "v1.0"}))
        self.assertEqual(result["at_v1_or_higher"], 2)
        self.assertEqual(result["clean_v1_or_higher"], 1)

    def test_exceptions_named(self):
        result = evaluate(snap({"P23": "v0.1", "P25": "v0.5", "P01": "v1.0"}))
        ids = [e["id"] for e in result["exceptions_below_v1"]]
        self.assertEqual(ids, ["P23", "P25"])

    def test_network_layer_partial(self):
        result = evaluate(snap({"P23": "v0.1", "P20": "v1.0"}))
        network = result["chain_layers"]["network"]
        self.assertTrue(network["covered"])
        self.assertFalse(network["fully_clean"])

    def test_deep_never_auto_closed(self):
        result = evaluate(snap({"P01": "v1.0"}))
        self.assertFalse(result["deep_closed"])
        self.assertTrue(result["deep_not_closed_reasons"])


if __name__ == "__main__":
    unittest.main()
