import unittest
from ch16 import run

class ChapterTests(unittest.TestCase):
    def test_finishes_without_tool_call(self):
        calls = []
        result = run(lambda evidence: "finish", lambda: calls.append(1) or {})
        self.assertEqual(result["status"], "finished")
        self.assertEqual(calls, [])

    def test_reads_then_finishes(self):
        actions = iter(["read", "finish"])
        result = run(lambda evidence: next(actions), lambda: {"pps": 1200})
        self.assertEqual(len(result["evidence"]), 1)
        self.assertEqual(result["steps"], 2)

    def test_step_budget_stops_loop(self):
        result = run(lambda evidence: "read", lambda: {"pps": 1}, 2)
        self.assertEqual(result["status"], "budget_exhausted")
        self.assertEqual(len(result["evidence"]), 2)

    def test_unknown_action_rejected_before_read(self):
        calls = []
        with self.assertRaises(ValueError):
            run(lambda evidence: "shell", lambda: calls.append(1) or {}, 2)
        self.assertEqual(calls, [])

    def test_non_dictionary_observation_rejected(self):
        with self.assertRaises(TypeError):
            run(lambda evidence: "read", lambda: "not evidence")

    def test_bool_budget_rejected(self):
        with self.assertRaises(ValueError):
            run(lambda evidence: "finish", lambda: {}, True)

    def test_non_callable_decider_rejected(self):
        with self.assertRaises(TypeError):
            run(None, lambda: {})

    def test_evidence_isolated_from_reader_mutation(self):
        source = {"nested": {"value": 1}}
        result = run(lambda evidence: "read" if not evidence else "finish",
                     lambda: source)
        source["nested"]["value"] = 9
        self.assertEqual(result["evidence"][0]["nested"]["value"], 1)
