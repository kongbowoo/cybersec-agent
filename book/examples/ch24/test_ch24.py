import unittest
from ch24 import read_telemetry

class ChapterTests(unittest.TestCase):
    def test_1(self):
        self.assertEqual(read_telemetry('192.0.2.1')['source'],'simulated')
    def test_2(self):
        with self.assertRaises(ValueError): read_telemetry('192.0.2.2')
