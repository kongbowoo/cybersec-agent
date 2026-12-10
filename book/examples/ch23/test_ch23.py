import unittest
from ch23 import route

class ChapterTests(unittest.TestCase):
    def test_1(self):
        self.assertEqual(route({'pps':1000,'status':''}),'review')
    def test_2(self):
        self.assertEqual(route({'pps':999,'status':''}),'record')
    def test_3(self):
        with self.assertRaises(ValueError): route({'pps':-1,'status':''})
