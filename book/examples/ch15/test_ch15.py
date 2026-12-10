import unittest
from ch15 import dispatch

class ChapterTests(unittest.TestCase):
    def test_authorized_call(self):
        self.assertEqual(dispatch("read_telemetry", '{"target":"192.0.2.1"}', {"192.0.2.1"}, 1)["remaining"], 0)
    def test_unknown_tool_rejected(self):
        with self.assertRaises(PermissionError):
            dispatch("other", "{}", set(), 1)
    def test_target_denied(self):
        with self.assertRaises(PermissionError):
            dispatch("read_telemetry", '{"target":"192.0.2.2"}', {"192.0.2.1"}, 1)
    def test_missing_target_rejected(self):
        with self.assertRaises(ValueError):
            dispatch("read_telemetry", "{}", set(), 1)
    def test_empty_budget_rejected(self):
        with self.assertRaises(ValueError):
            dispatch("read_telemetry", "{}", set(), 0)
    def test_bool_budget_rejected(self):
        with self.assertRaises(TypeError):
            dispatch("read_telemetry", "{}", set(), True)
    def test_malformed_json_rejected(self):
        with self.assertRaises(ValueError):
            dispatch("read_telemetry", "{", set(), 1)
    def test_canonical_ip_matching(self):
        self.assertEqual(dispatch("read_telemetry", '{"target":"2001:db8::1"}', {"2001:0db8:0000:0000:0000:0000:0000:0001"}, 1)["target"], "2001:db8::1")
