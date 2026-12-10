import unittest
from ch21 import telemetry

class ChapterTests(unittest.TestCase):
    def test_1(self):
        self.assertEqual(telemetry('192.0.2.1')['pps'],1200)
    def test_2(self):
        with self.assertRaises(PermissionError): telemetry('192.0.2.2')
