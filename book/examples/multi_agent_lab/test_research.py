import asyncio
import unittest
from research import run_research

class ResearchTests(unittest.IsolatedAsyncioTestCase):
    async def test_end_to_end_evidence(self):
        result = await run_research()
        self.assertEqual(result["mode"], "offline_simulation")
        self.assertEqual(len(result["evidence"]), 3)
        self.assertEqual(result["supervisor_calls"], 3)
        self.assertEqual(result["report"]["status"], "review")
    async def test_worker_roles_all_return(self):
        result = await run_research()
        self.assertEqual(set(result["worker_status"].values()), {"ok"})
    async def test_invalid_target_rejected(self):
        with self.assertRaises(ValueError):
            await run_research("bad-target")
    async def test_evidence_provenance_present(self):
        result = await run_research()
        self.assertTrue(all(item["source"] for item in result["evidence"]))

if __name__ == "__main__":
    unittest.main()
