import unittest
from ch04 import Registry, demo

class ChapterTests(unittest.TestCase):
    def test_authorized_call(self):
        self.assertEqual(demo().call("telemetry", "analyst")["pps"], 1200)
    def test_unknown_principal_denied(self):
        with self.assertRaises(PermissionError):
            demo().call("telemetry", "untrusted")
    def test_missing_tool(self):
        with self.assertRaises(KeyError):
            demo().call("unknown", "analyst")
    def test_duplicate_tool(self):
        with self.assertRaises(ValueError):
            demo().register("telemetry", "x", lambda: {})
    def test_empty_scope_rejected(self):
        with self.assertRaises(ValueError):
            demo().register("other", "", lambda: {})
