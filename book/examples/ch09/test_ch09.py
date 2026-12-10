import unittest
import asyncio
from ch09 import batch

class ChapterTests(unittest.TestCase):
    def test_1(self):
        self.assertEqual(asyncio.run(batch([('a',0),('b',0)])),['a','b'])
    def test_2(self):
        self.assertEqual(asyncio.run(batch([('a',.1)],timeout=.001)),['timeout'])
    def test_3(self):
        self.assertEqual(asyncio.run(batch([])),[])
    def test_4(self):
        with self.assertRaises(ValueError): asyncio.run(batch([],0))
