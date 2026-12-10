import unittest
from ch05 import run, simulated

class ChapterTests(unittest.TestCase):
    def test_review(self):
        self.assertEqual(run("192.0.2.1", {"192.0.2.1"}, simulated)["status"], "review")
    def test_target_denied(self):
        with self.assertRaises(PermissionError):
            run("192.0.2.2", {"192.0.2.1"}, simulated)
    def test_zero_budget(self):
        self.assertEqual(run("192.0.2.1", {"192.0.2.1"}, simulated, 0)["evidence"], [])
    def test_invalid_baseline(self):
        with self.assertRaises(ValueError):
            run("192.0.2.1", {"192.0.2.1"}, lambda _: {"pps": 1, "baseline": 0, "source": "test"})
    def test_invalid_target(self):
        with self.assertRaises(ValueError):
            run("invalid", set(), simulated)
    def test_bool_pps_rejected(self):
        with self.assertRaises(TypeError):
            run("192.0.2.1", {"192.0.2.1"}, lambda _: {"pps": True, "baseline": 1, "source": "test"})
    def test_missing_source_rejected(self):
        with self.assertRaises(ValueError):
            run("192.0.2.1", {"192.0.2.1"}, lambda _: {"pps": 1, "baseline": 1})
