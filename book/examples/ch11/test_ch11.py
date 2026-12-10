import unittest
from ch11 import probabilities

class ChapterTests(unittest.TestCase):
    def test_probabilities_sum_to_one(self):
        self.assertAlmostEqual(sum(probabilities([3, 2, 1])), 1.0)
    def test_lower_temperature_sharpens_distribution(self):
        self.assertGreater(probabilities([3, 2], 0.5)[0], probabilities([3, 2], 2)[0])
    def test_large_logits_are_stable(self):
        self.assertEqual(probabilities([1000, 1000]), [0.5, 0.5])
    def test_empty_logits_rejected(self):
        with self.assertRaises(ValueError):
            probabilities([])
    def test_zero_temperature_rejected(self):
        with self.assertRaises(ValueError):
            probabilities([1, 2], 0)
    def test_nan_logit_rejected(self):
        with self.assertRaises(ValueError):
            probabilities([1, float("nan")])
    def test_bool_logit_rejected(self):
        with self.assertRaises(TypeError):
            probabilities([True, 1])
