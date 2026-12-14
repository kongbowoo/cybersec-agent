import asyncio
import unittest
from parallel import run_bounded

class ParallelTests(unittest.IsolatedAsyncioTestCase):
    async def test_success_and_timeout(self):
        async def quick():
            return {"pps": 10}
        async def slow():
            await asyncio.sleep(0.1)
            return {"matches": 0}
        result = await run_bounded({"quick": quick, "slow": slow}, timeout_seconds=0.01)
        self.assertEqual(result["quick"]["status"], "ok")
        self.assertEqual(result["slow"]["status"], "timeout")
    async def test_worker_error_is_structured(self):
        async def broken():
            raise RuntimeError("secret details should not leak")
        result = await run_bounded({"broken": broken})
        self.assertEqual(result["broken"]["status"], "error")
        self.assertEqual(result["broken"]["error"], "RuntimeError")
        self.assertNotIn("secret", str(result))
    async def test_non_dictionary_rejected(self):
        async def invalid():
            return "not a dict"
        self.assertEqual((await run_bounded({"bad": invalid}))["bad"]["status"], "error")
    async def test_invalid_limits(self):
        with self.assertRaises(ValueError):
            await run_bounded({}, timeout_seconds=0)
    async def test_empty_jobs(self):
        self.assertEqual(await run_bounded({}), {})

if __name__ == "__main__":
    unittest.main()
