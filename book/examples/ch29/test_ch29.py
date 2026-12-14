import unittest
from ch29 import rrf, hybrid_search

class FusionTests(unittest.TestCase):
    def test_shared_document_ranks_high(self):
        self.assertEqual(rrf([["a", "b"], ["b", "c"]])[0][0], "b")
    def test_duplicate_in_one_list_counted_once(self):
        result = dict(rrf([["a", "a", "b"]]))
        self.assertEqual(result["a"], 1 / 61)
    def test_empty_rankings(self):
        self.assertEqual(rrf([]), [])
    def test_invalid_k(self):
        with self.assertRaises(ValueError):
            rrf([], True)
    def test_invalid_doc_id(self):
        with self.assertRaises(ValueError):
            rrf([[""]])
    def test_limit(self):
        with self.assertRaises(ValueError):
            hybrid_search([], [], limit=0)

if __name__ == "__main__":
    unittest.main()
