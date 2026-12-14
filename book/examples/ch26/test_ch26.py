import unittest
from ch26 import tokenize, embed, cosine, rank

class EmbeddingTests(unittest.TestCase):
    def test_tokenize_case_insensitive(self):
        self.assertEqual(tokenize("DNS dns"), ["dns", "dns"])
    def test_chinese_tokenization_is_explicit(self):
        self.assertEqual(tokenize("网络安全"), list("网络安全"))
    def test_identical_vectors_similarity_one(self):
        self.assertAlmostEqual(cosine(embed("dns query"), embed("dns query")), 1.0)
    def test_empty_vector_similarity_zero(self):
        self.assertEqual(cosine(embed(""), embed("dns")), 0.0)
    def test_rank_is_deterministic(self):
        result = rank("dns", {"b": "http", "a": "dns"})
        self.assertEqual(result[0][0], "a")
    def test_non_string_rejected(self):
        with self.assertRaises(TypeError):
            embed(None)

if __name__ == "__main__":
    unittest.main()
