import unittest
from ch05 import run, simulated

class ChapterTests(unittest.TestCase):
    def test_1(self):
        self.assertEqual(run('192.0.2.1',{'192.0.2.1'},simulated)['status'],'review')
    def test_2(self):
        with self.assertRaises(PermissionError):
            run('192.0.2.2',{'192.0.2.1'},simulated)
    def test_3(self):
        self.assertEqual(run('192.0.2.1',{'192.0.2.1'},simulated,0)['evidence'],[])
    def test_4(self):
        with self.assertRaises(ValueError):
            run('192.0.2.1',{'192.0.2.1'},lambda _: {'pps':1,'baseline':0})
    def test_5(self):
        with self.assertRaises(ValueError):
            run('invalid',set(),simulated)
