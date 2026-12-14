import unittest
from service import run_demo

class ServiceTests(unittest.TestCase):
    def test_demo_integrates_four_evidence_sources(self):
        result = run_demo()
        self.assertEqual(result["mode"], "offline-simulation")
        self.assertEqual(len(result["evidence"]), 4)
        self.assertEqual(result["recommendation"], "analyst_review_only")
    def test_evidence_ids_unique(self):
        result = run_demo()
        ids = [e["id"] for e in result["evidence"]]
        self.assertEqual(len(ids), len(set(ids)))
    def test_evidence_hashes_present(self):
        result = run_demo()
        self.assertTrue(all(len(e["sha256"]) == 64 for e in result["evidence"]))
    def test_no_production_actions(self):
        result = run_demo()
        self.assertIn("No live network access", result["safety"])
        self.assertEqual(result["tool_calls"], 4)

if __name__ == "__main__":
    unittest.main()
