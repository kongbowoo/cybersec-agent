import sqlite3
import unittest
from ch27 import initialize, add, search, cosine

class VectorStoreTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        initialize(self.db)
        add(self.db, "a", "dns-1", "DNS", [1, 0], "rfc")
        add(self.db, "b", "dns-2", "DNS", [1, 0], "private")
    def tearDown(self):
        self.db.close()
    def test_tenant_isolation(self):
        self.assertEqual([x["id"] for x in search(self.db, "a", "DNS", [1, 0])], ["dns-1"])
    def test_protocol_filter(self):
        add(self.db, "a", "http-1", "HTTP", [1, 0], "report")
        self.assertEqual([x["id"] for x in search(self.db, "a", "DNS", [1, 0])], ["dns-1"])
    def test_dimension_mismatch(self):
        with self.assertRaises(ValueError):
            cosine([1, 0], [1])
    def test_invalid_k(self):
        with self.assertRaises(ValueError):
            search(self.db, "a", "DNS", [1, 0], True)
    def test_invalid_vector_rejected(self):
        with self.assertRaises(ValueError):
            add(self.db, "a", "bad", "DNS", [float("nan")], "source")

if __name__ == "__main__":
    unittest.main()
