import unittest
from ch08 import timed, count, samples

class ChapterTests(unittest.TestCase):
    def test_1(self):
        self.assertEqual(count(samples()),2)
    def test_2(self):
        self.assertEqual(count.__name__,'count')
    def test_3(self):
        g=samples()
        self.assertEqual(list(g),[50,100,200])
        self.assertEqual(list(g),[])
    def test_4(self):
        @timed
        def fail(): raise RuntimeError('x')
        with self.assertRaises(RuntimeError): fail()
