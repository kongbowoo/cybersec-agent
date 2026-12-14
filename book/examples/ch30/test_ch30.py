import sqlite3
import unittest
from ch30 import initialize, remember, recall, delete_memory, purge_expired

class MemoryTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        initialize(self.db)
        remember(self.db, "team-a", "baseline", "100 pps", "telemetry", 100, 200)
        remember(self.db, "team-b", "baseline", "500 pps", "telemetry", 100, 300)
    def tearDown(self):
        self.db.close()
    def test_tenant_isolation(self):
        self.assertEqual(recall(self.db, "team-a", 150)[0]["value"], "100 pps")
    def test_expired_not_returned(self):
        self.assertEqual(recall(self.db, "team-a", 200), [])
    def test_delete_scoped_to_tenant(self):
        self.assertTrue(delete_memory(self.db, "team-a", "baseline"))
        self.assertEqual(recall(self.db, "team-b", 150)[0]["value"], "500 pps")
    def test_purge_expired(self):
        self.assertEqual(purge_expired(self.db, 200), 1)
    def test_invalid_expiry(self):
        with self.assertRaises(ValueError):
            remember(self.db, "team-a", "bad", "v", "s", 200, 200)
    def test_source_provenance(self):
        self.assertEqual(recall(self.db, "team-a", 150)[0]["source"], "telemetry")

if __name__ == "__main__":
    unittest.main()
