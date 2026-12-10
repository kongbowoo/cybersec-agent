import unittest
from ch17 import react

class ChapterTests(unittest.TestCase):
    def test_1(self):
        self.assertEqual(react(lambda:1200,lambda:100)['status'],'review')
    def test_2(self):
        self.assertEqual(react(lambda:0,lambda:1/0)['status'],'no_traffic')
    def test_3(self):
        self.assertEqual(react(lambda:1,lambda:0)['status'],'unknown')
    def test_4(self):
        with self.assertRaises(ValueError): react(lambda:-1,lambda:1)
