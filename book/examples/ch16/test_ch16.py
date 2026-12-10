import unittest
from ch16 import run

class ChapterTests(unittest.TestCase):
    def test_1(self):
        self.assertEqual(run(lambda e:'finish',lambda:{})['status'],'finished')
    def test_2(self):
        self.assertEqual(len(run(lambda e:'read',lambda:{},2)['evidence']),2)
    def test_3(self):
        with self.assertRaises(ValueError): run(lambda e:'bad',lambda:{})
    def test_4(self):
        with self.assertRaises(ValueError): run(lambda e:'read',lambda:{},0)
