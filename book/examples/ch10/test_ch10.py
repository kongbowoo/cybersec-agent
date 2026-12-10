import unittest
from ch10 import parse_response

class ChapterTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(parse_response(200, b'{"pps":1}'), {"pps": 1})
    def test_bad_status(self):
        with self.assertRaises(ValueError):
            parse_response(500, b"{}")
    def test_body_limit(self):
        with self.assertRaises(ValueError):
            parse_response(200, b'{"pps":1}', 1)
    def test_bool_metric(self):
        with self.assertRaises(ValueError):
            parse_response(200, b'{"pps":true}')
    def test_invalid_json(self):
        with self.assertRaises(ValueError):
            parse_response(200, b"not json")
    def test_wrong_body_type(self):
        with self.assertRaises(TypeError):
            parse_response(200, '{"pps":1}')
    def test_bool_status(self):
        with self.assertRaises(ValueError):
            parse_response(True, b'{"pps":1}')
