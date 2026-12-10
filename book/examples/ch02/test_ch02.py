import unittest
from ch02 import route

class ChapterTests(unittest.TestCase):
    def test_1(self):
        self.assertEqual(route('explain')['mode'],'answer')
    def test_2(self):
        self.assertEqual(route('inspect',1200)['evidence']['pps'],1200)
    def test_3(self):
        self.assertEqual(route('unknown')['mode'],'clarify')
    def test_4(self):
        with self.assertRaises(ValueError):
            route('inspect',-1)
