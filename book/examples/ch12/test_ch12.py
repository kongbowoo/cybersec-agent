import unittest
from ch12 import budget, cost, Decimal

class ChapterTests(unittest.TestCase):
    def test_1(self):
        self.assertEqual(budget(6000,1000,8192),1192)
    def test_2(self):
        self.assertLess(budget(9000,1000,8192),0)
    def test_3(self):
        self.assertEqual(cost(6000,1000,Decimal('2'),Decimal('8')),Decimal('.02'))
    def test_4(self):
        with self.assertRaises(ValueError): budget(-1,0,100)
