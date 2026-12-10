import unittest
from ch07 import Sample, Analyzer, DemoReader

class ChapterTests(unittest.TestCase):
    def test_demo_reader(self):
        self.assertEqual(Analyzer(DemoReader()).ratio(), 12)
    def test_fake_reader(self):
        class Fake:
            def read(self):
                return Sample(50, 100)
        self.assertEqual(Analyzer(Fake()).ratio(), 0.5)
    def test_zero_baseline(self):
        class Fake:
            def read(self):
                return Sample(1, 0)
        with self.assertRaises(ValueError):
            Analyzer(Fake()).ratio()
    def test_bool_metric(self):
        class Fake:
            def read(self):
                return Sample(True, 100)
        with self.assertRaises(TypeError):
            Analyzer(Fake()).ratio()
    def test_wrong_return_type(self):
        class Fake:
            def read(self):
                return {"pps": 1, "baseline": 1}
        with self.assertRaises(TypeError):
            Analyzer(Fake()).ratio()
