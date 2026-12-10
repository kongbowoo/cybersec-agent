import unittest
from ch02 import route

class ChapterTests(unittest.TestCase):
    def test_explain(self):
        self.assertEqual(route("explain")["mode"], "answer")
    def test_inspect(self):
        self.assertEqual(route("inspect", 1200)["evidence"]["pps"], 1200)
    def test_unknown_intent(self):
        self.assertEqual(route("unknown")["mode"], "clarify")
    def test_negative_pps(self):
        with self.assertRaises(ValueError):
            route("inspect", -1)
    def test_bool_pps(self):
        with self.assertRaises(TypeError):
            route("inspect", True)
    def test_non_string_intent(self):
        with self.assertRaises(TypeError):
            route(None)
