import unittest
from ch06 import aggregate

class ChapterTests(unittest.TestCase):
    def test_1(self):
        self.assertEqual(aggregate([('a',1),('a',2)]),{'a':3})
    def test_2(self):
        self.assertEqual(aggregate([]),{})
    def test_3(self):
        self.assertEqual(aggregate(iter([('a',1),('b',2)])),{'a':1,'b':2})
    def test_4(self):
        with self.assertRaises(ValueError):
            aggregate([('a',-1)])
