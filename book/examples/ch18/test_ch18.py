import unittest
from graphlib import CycleError
from ch18 import plan

class ChapterTests(unittest.TestCase):
    def test_dependencies_precede_dependents(self):
        result = plan({"collect": set(), "compare": {"collect"}})
        self.assertLess(result.index("collect"), result.index("compare"))

    def test_empty_graph(self):
        self.assertEqual(plan({}), [])

    def test_unknown_dependency_rejected(self):
        with self.assertRaises(ValueError):
            plan({"collect": {"missing"}})

    def test_cycle_rejected(self):
        with self.assertRaises(CycleError):
            plan({"a": {"b"}, "b": {"a"}})

    def test_self_dependency_rejected_as_cycle(self):
        with self.assertRaises(CycleError):
            plan({"a": {"a"}})

    def test_non_mapping_rejected(self):
        with self.assertRaises(TypeError):
            plan([])

    def test_string_dependency_rejected(self):
        with self.assertRaises(TypeError):
            plan({"a": "b"})

    def test_ready_order_is_deterministic(self):
        result = plan({"z": set(), "b": set(), "merge": {"z", "b"}})
        self.assertEqual(result, ["b", "z", "merge"])
