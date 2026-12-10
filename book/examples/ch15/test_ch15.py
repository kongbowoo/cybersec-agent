import unittest
from ch15 import dispatch

class ChapterTests(unittest.TestCase):
    def test_1(self):
        self.assertEqual(dispatch('read_telemetry','{"target":"192.0.2.1"}',{'192.0.2.1'},1)['remaining'],0)
    def test_2(self):
        with self.assertRaises(PermissionError): dispatch('other','{}',set(),1)
    def test_3(self):
        with self.assertRaises(PermissionError): dispatch('read_telemetry','{"target":"192.0.2.2"}',{'192.0.2.1'},1)
    def test_4(self):
        with self.assertRaises(ValueError): dispatch('read_telemetry','{}',set(),1)
    def test_5(self):
        with self.assertRaises(ValueError): dispatch('read_telemetry','{}',set(),0)
