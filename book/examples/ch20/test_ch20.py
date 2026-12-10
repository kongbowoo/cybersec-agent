import unittest
from ch20 import Task

class ChapterTests(unittest.TestCase):
    def test_1(self):
        t=Task('a')
        t.approve(t.digest(),True)
        self.assertEqual(t.state,'approved')
    def test_2(self):
        t=Task('a')
        with self.assertRaises(PermissionError): t.approve(t.digest(),False)
    def test_3(self):
        t=Task('a')
        old=t.digest()
        t.revise('b')
        with self.assertRaises(ValueError): t.approve(old,True)
    def test_4(self):
        t=Task('a')
        t.approve(t.digest(),True)
        with self.assertRaises(ValueError): t.approve(t.digest(),True)
