import unittest
from ch03 import observe, plan

class ChapterTests(unittest.TestCase):
    def test_1(self):
        self.assertEqual(observe(['A.example.','a.example'])['unique'],1)
    def test_2(self):
        self.assertEqual(plan([]),['collect_more'])
    def test_3(self):
        self.assertEqual(plan(['a','b','c','d']),['compare_baseline','manual_review'])
    def test_4(self):
        self.assertEqual(plan(['a']*4),['record_evidence'])
    def test_5(self):
        with self.assertRaises(ValueError):
            observe(['.'])
