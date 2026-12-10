import unittest
from ch14 import validate

class ChapterTests(unittest.TestCase):
    def test_1(self):
        self.assertEqual(validate('{"status":"review","evidence_ids":["e1"]}',{'e1'})['status'],'review')
    def test_2(self):
        with self.assertRaises(ValueError): validate('{"status":"review","evidence_ids":["fake"]}',{'e1'})
    def test_3(self):
        with self.assertRaises(ValueError): validate('{"status":"review","evidence_ids":[]}',set())
    def test_4(self):
        with self.assertRaises(ValueError): validate('{}',set())
