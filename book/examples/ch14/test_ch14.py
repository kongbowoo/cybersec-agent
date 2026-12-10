import unittest
from ch14 import validate

class ChapterTests(unittest.TestCase):
    def test_valid_response(self):
        self.assertEqual(validate('{"status":"review","evidence_ids":["e1"]}', {"e1"})["status"], "review")
    def test_unknown_evidence_rejected(self):
        with self.assertRaises(ValueError):
            validate('{"status":"review","evidence_ids":["fake"]}', {"e1"})
    def test_review_requires_evidence(self):
        with self.assertRaises(ValueError):
            validate('{"status":"review","evidence_ids":[]}', set())
    def test_wrong_fields_rejected(self):
        with self.assertRaises(ValueError):
            validate("{}", set())
    def test_invalid_json_rejected(self):
        with self.assertRaises(ValueError):
            validate("{", set())
    def test_duplicate_evidence_rejected(self):
        with self.assertRaises(ValueError):
            validate('{"status":"review","evidence_ids":["e1","e1"]}', {"e1"})
    def test_non_string_status_rejected(self):
        with self.assertRaises(ValueError):
            validate('{"status":true,"evidence_ids":[]}', set())
