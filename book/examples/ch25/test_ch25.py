import unittest
from ch25 import combine

class ChapterTests(unittest.TestCase):
    def test_1(self):
        self.assertEqual(len(combine({'pps':1},{'source':'simulated'})['evidence']),2)
    def test_2(self):
        self.assertEqual(combine({}, {})['status'],'review')
