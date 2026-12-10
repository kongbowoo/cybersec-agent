import unittest
from ch17 import react

class ChapterTests(unittest.TestCase):
    def test_ratio_over_threshold_requests_review(self):
        self.assertEqual(react(lambda: 1200, lambda: 100)["status"], "review")

    def test_zero_traffic_does_not_read_baseline(self):
        calls = []
        result = react(lambda: 0, lambda: calls.append(1) or 100)
        self.assertEqual(result["status"], "no_traffic_observed")
        self.assertEqual(calls, [])

    def test_missing_baseline_is_unknown(self):
        self.assertEqual(react(lambda: 100, lambda: None)["status"], "unknown")

    def test_zero_baseline_is_unknown(self):
        self.assertEqual(react(lambda: 100, lambda: 0)["status"], "unknown")

    def test_negative_current_rejected(self):
        with self.assertRaises(ValueError):
            react(lambda: -1, lambda: 1)

    def test_bool_threshold_rejected(self):
        with self.assertRaises(TypeError):
            react(lambda: 1, lambda: 1, True)

    def test_non_finite_pps_rejected(self):
        with self.assertRaises(ValueError):
            react(lambda: float("nan"), lambda: 1)

    def test_low_ratio_does_not_trigger_review(self):
        self.assertEqual(react(lambda: 500, lambda: 100)["status"], "no_threshold_hit")
