import unittest
from ch07 import Sample, Analyzer, DemoReader

class ChapterTests(unittest.TestCase):
    def test_1(self):
        self.assertEqual(Analyzer(DemoReader()).ratio(),12)
    def test_2(self):
        class Fake:
            def read(self): return Sample(50,100)
        self.assertEqual(Analyzer(Fake()).ratio(),.5)
    def test_3(self):
        class Fake:
            def read(self): return Sample(1,0)
        with self.assertRaises(ValueError): Analyzer(Fake()).ratio()
