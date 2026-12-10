import unittest
from ch11 import probabilities

class ChapterTests(unittest.TestCase):
    def test_1(self):
        self.assertAlmostEqual(sum(probabilities([3,2,1])),1)
    def test_2(self):
        self.assertGreater(probabilities([3,2],.5)[0],probabilities([3,2],2)[0])
    def test_3(self):
        self.assertEqual(probabilities([1000,1000]),[.5,.5])
    def test_4(self):
        with self.assertRaises(ValueError): probabilities([],1)
