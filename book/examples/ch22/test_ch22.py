import unittest
from ch22 import normalize, classify

class ChapterTests(unittest.TestCase):
    def test_1(self):
        self.assertEqual(classify(normalize({'pps':1200})),'review')
    def test_2(self):
        self.assertEqual(classify(normalize({'pps':999})),'no_threshold_hit')
    def test_3(self):
        with self.assertRaises(ValueError): normalize({'pps':True})
