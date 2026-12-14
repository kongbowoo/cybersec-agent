import unittest
from ch28 import retrieve, grounded_response

class RAGTests(unittest.TestCase):
    def test_dns_retrieval(self):
        self.assertEqual(retrieve("DNS questions")[0].doc_id, "rfc1035-demo")
    def test_no_evidence_refuses(self):
        self.assertEqual(grounded_response("unrelated xyz")[ "status"], "insufficient_evidence")
    def test_citations_map_to_claims(self):
        result = grounded_response("HTTP streams")
        self.assertEqual(result["claims"][0]["evidence_id"], result["citations"][0]["evidence_id"])
    def test_invalid_query(self):
        with self.assertRaises(TypeError):
            retrieve(None)
    def test_invalid_k(self):
        with self.assertRaises(ValueError):
            retrieve("DNS", True)

if __name__ == "__main__":
    unittest.main()
