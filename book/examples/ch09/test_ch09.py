import unittest
import asyncio
from ch09 import batch

class ChapterTests(unittest.TestCase):
    def test_success(self):
        self.assertEqual(asyncio.run(batch([("a", 0), ("b", 0)])), ["a", "b"])
    def test_timeout(self):
        self.assertEqual(asyncio.run(batch([("a", 0.1)], timeout=0.001)), ["timeout"])
    def test_empty(self):
        self.assertEqual(asyncio.run(batch([])), [])
    def test_invalid_limit(self):
        with self.assertRaises(ValueError):
            asyncio.run(batch([], 0))
    def test_negative_delay(self):
        with self.assertRaises(ValueError):
            asyncio.run(batch([("a", -1)]))
    def test_bool_limit(self):
        with self.assertRaises(ValueError):
            asyncio.run(batch([], True))
    def test_invalid_timeout(self):
        with self.assertRaises(ValueError):
            asyncio.run(batch([], timeout=0))
