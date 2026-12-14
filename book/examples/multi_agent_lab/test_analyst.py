import unittest
from contracts import Evidence
from analyst import analyze

class AnalystTests(unittest.TestCase):
    def test_high_traffic_is_review_not_confirmed_attack(self):
        result = analyze([
            Evidence("t1", "telemetry", "traffic", {"pps": 1000, "baseline_pps": 100}),
            Evidence("i1", "feed", "threat_intel", {"matches": 0})])
        self.assertEqual(result["status"], "review")
        self.assertNotIn("confirmed", result["conclusion"].lower())
    def test_missing_evidence(self):
        self.assertEqual(analyze([])["status"], "insufficient_evidence")
    def test_invalid_baseline(self):
        result = analyze([Evidence("t1", "telemetry", "traffic", {"pps": 100, "baseline_pps": 0})])
        self.assertEqual(result["status"], "invalid_evidence")
    def test_duplicate_evidence_id(self):
        e = Evidence("same", "source", "traffic", {"pps": 1, "baseline_pps": 1})
        with self.assertRaises(ValueError):
            analyze([e, e])
    def test_evidence_ids_referenced(self):
        result = analyze([
            Evidence("t1", "telemetry", "traffic", {"pps": 100, "baseline_pps": 100}),
            Evidence("i1", "feed", "threat_intel", {"matches": 0})])
        self.assertEqual(set(result["evidence_ids"]), {"t1", "i1"})

if __name__ == "__main__":
    unittest.main()
