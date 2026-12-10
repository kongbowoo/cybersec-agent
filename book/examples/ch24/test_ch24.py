import unittest
from ch24 import read_telemetry, client

class ChapterTests(unittest.TestCase):
    def test_read(self):
        self.assertEqual(read_telemetry("192.0.2.1")["source"], "simulated")
    def test_denied(self):
        with self.assertRaises(ValueError):
            read_telemetry("192.0.2.2")

class ProtocolTests(unittest.IsolatedAsyncioTestCase):
    async def test_stdio_roundtrip(self):
        try:
            import mcp
        except ImportError:
            self.skipTest("mcp not installed")
        result = await client()
        self.assertFalse(result.isError)
