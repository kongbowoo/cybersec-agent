import unittest
from ch04 import Registry, demo

class ChapterTests(unittest.TestCase):
    def test_1(self):
        self.assertEqual(demo().call('telemetry',{'traffic:read'})['pps'],1200)
    def test_2(self):
        with self.assertRaises(PermissionError):
            demo().call('telemetry',set())
    def test_3(self):
        with self.assertRaises(KeyError):
            demo().call('unknown',set())
    def test_4(self):
        with self.assertRaises(ValueError):
            demo().register('telemetry','x',lambda: {})
