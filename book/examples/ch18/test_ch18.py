import unittest
from graphlib import CycleError
from ch18 import plan

class ChapterTests(unittest.TestCase):
    def test_1(self):
        p=plan({'a':set(),'b':{'a'}})
        self.assertLess(p.index('a'),p.index('b'))
    def test_2(self):
        self.assertEqual(plan({}),[])
    def test_3(self):
        with self.assertRaises(ValueError): plan({'a':{'missing'}})
    def test_4(self):
        with self.assertRaises(CycleError): plan({'a':{'b'},'b':{'a'}})
