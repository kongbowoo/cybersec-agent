import unittest
from ch25 import combine

class ChapterTests(unittest.TestCase):
    def test_merge(self):
        self.assertEqual(len(combine({"pps": 1}, {"source": "simulated"})["evidence"]), 2)
    def test_missing(self):
        self.assertEqual(combine({}, {})["status"], "insufficient_evidence")
    def test_type(self):
        with self.assertRaises(TypeError):
            combine([], {})
    def test_snapshot(self):
        source = {"pps": 1}
        result = combine(source, {"source": "simulated"})
        source["pps"] = 2
        self.assertEqual(result["evidence"][0]["pps"], 1)
