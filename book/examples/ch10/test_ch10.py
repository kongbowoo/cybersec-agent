import unittest
from ch10 import parse_response

class ChapterTests(unittest.TestCase):
    def test_1(self):
        self.assertEqual(parse_response(200,b'{"pps":1}'),{'pps':1})
    def test_2(self):
        with self.assertRaises(ValueError): parse_response(500,b'{}')
    def test_3(self):
        with self.assertRaises(ValueError): parse_response(200,b'{}',1)
    def test_4(self):
        with self.assertRaises(ValueError): parse_response(200,b'{"pps":true}')
    def test_5(self):
        with self.assertRaises(ValueError): parse_response(200,b'not json')
