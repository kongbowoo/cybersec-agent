import unittest
from unittest.mock import patch
from ch21 import telemetry, live

class ChapterTests(unittest.TestCase):
    def test_read(self):
        self.assertEqual(telemetry("192.0.2.1")["pps"], 1200)
    def test_denied(self):
        with self.assertRaises(PermissionError):
            telemetry("192.0.2.2")
    def test_missing_config(self):
        with patch.dict("os.environ", {}, clear=True):
            with self.assertRaises(RuntimeError):
                live()
