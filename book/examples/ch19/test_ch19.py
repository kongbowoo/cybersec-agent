import unittest
from ch19 import Tools, demo

class ChapterTests(unittest.TestCase):
    def test_authorized_read(self):
        result = demo().execute("read_telemetry", {"target": "192.0.2.1"},
                                {"traffic:read"}, {"192.0.2.1"})
        self.assertEqual(result["pps"], 1200)

    def test_unknown_tool_rejected(self):
        with self.assertRaises(PermissionError):
            demo().execute("delete_rule", {}, {"traffic:read"}, set())

    def test_missing_scope_rejected(self):
        with self.assertRaises(PermissionError):
            demo().execute("read_telemetry", {"target": "192.0.2.1"}, set(), {"192.0.2.1"})

    def test_invalid_arguments_rejected(self):
        with self.assertRaises(ValueError):
            demo().execute("read_telemetry", {}, {"traffic:read"}, set())

    def test_target_outside_allowlist_rejected(self):
        with self.assertRaises(PermissionError):
            demo().execute("read_telemetry", {"target": "192.0.2.2"},
                           {"traffic:read"}, {"192.0.2.1"})

    def test_allowlist_ip_is_canonicalized(self):
        result = demo().execute("read_telemetry", {"target": "2001:db8::1"},
                                {"traffic:read"},
                                {"2001:0db8:0000:0000:0000:0000:0000:0001"})
        self.assertEqual(result["target"], "2001:db8::1")

    def test_duplicate_registration_rejected(self):
        tools = demo()
        with self.assertRaises(ValueError):
            tools.register("read_telemetry", "traffic:read", lambda target: {})

    def test_tool_not_called_when_denied(self):
        calls = []
        tools = Tools()
        tools.register("read_telemetry", "traffic:read",
                       lambda target: calls.append(target) or {})
        with self.assertRaises(PermissionError):
            tools.execute("read_telemetry", {"target": "192.0.2.1"}, set(), {"192.0.2.1"})
        self.assertEqual(calls, [])
