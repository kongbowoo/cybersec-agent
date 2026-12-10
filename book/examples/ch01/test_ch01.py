import unittest
from ch01 import Observation, analyze

class AgentTests(unittest.TestCase):
    def test_review(self):
        self.assertEqual(analyze([Observation(1000, 100)]).status, "review")
    def test_normal(self):
        self.assertEqual(analyze([Observation(999, 100)]).status, "no_threshold_hit")
    def test_empty(self):
        self.assertEqual(analyze([]).status, "no_data")
    def test_budget(self):
        self.assertEqual(analyze([Observation(1, 100)] * 4, 2).status, "budget_exhausted")
    def test_invalid_baseline(self):
        with self.assertRaises(ValueError):
            analyze([Observation(1, 0)])
    def test_negative_pps(self):
        with self.assertRaises(ValueError):
            analyze([Observation(-1, 100)])
    def test_invalid_budget(self):
        with self.assertRaises(ValueError):
            analyze([], 0)
    def test_early_stop(self):
        self.assertEqual(len(analyze([Observation(1000, 100), Observation(1, 100)]).evidence), 1)
    def test_bool_metric_rejected(self):
        with self.assertRaises(TypeError):
            analyze([Observation(True, 100)])
    def test_wrong_sample_type_rejected(self):
        with self.assertRaises(TypeError):
            analyze([{"pps": 10, "baseline": 1}])
