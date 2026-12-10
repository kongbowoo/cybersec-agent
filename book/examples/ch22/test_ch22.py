import unittest
from ch22 import normalize, classify, build

class ChapterTests(unittest.TestCase):
    def test_review(self):
        self.assertEqual(classify({"pps": 1200}), "review")
    def test_low(self):
        self.assertEqual(classify({"pps": 999}), "no_threshold_hit")
    def test_bool(self):
        with self.assertRaises(ValueError):
            normalize({"pps": True})
    def test_missing(self):
        with self.assertRaises(ValueError):
            normalize({})
    def test_batch(self):
        try:
            import langchain_core
        except ImportError:
            self.skipTest("langchain-core not installed")
        self.assertEqual(build().batch([{"pps": 1000}, {"pps": 0}]),
                         ["review", "no_threshold_hit"])
