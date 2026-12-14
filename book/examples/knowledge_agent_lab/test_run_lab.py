import unittest
from run_lab import run

class KnowledgeAgentLabTests(unittest.TestCase):
    def test_end_to_end_returns_evidence(self):
        result = run()
        self.assertEqual(result["mode"], "offline_simulation")
        self.assertTrue(result["fused_evidence"])
        self.assertTrue(all(item["source"].startswith("internal://") for item in result["fused_evidence"]))
    def test_memory_is_returned(self):
        result = run()
        self.assertEqual(result["memory"][0]["key"], "last-query")
    def test_protocol_scope_excludes_http(self):
        result = run()
        self.assertNotIn("http2-reset", [item["id"] for item in result["fused_evidence"]])
    def test_empty_query_has_no_fabricated_candidates(self):
        result = run("")
        self.assertEqual(result["keyword_candidates"], [])
        self.assertEqual(result["semantic_candidates"], [])

if __name__ == "__main__":
    unittest.main()
