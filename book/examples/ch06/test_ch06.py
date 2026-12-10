import unittest
from ch06 import aggregate

class ChapterTests(unittest.TestCase):
    def test_sum_by_target(self):
        self.assertEqual(aggregate([("a", 1), ("a", 2)]), {"a": 3})
    def test_empty(self):
        self.assertEqual(aggregate([]), {})
    def test_iterable(self):
        self.assertEqual(aggregate(iter([("a", 1), ("b", 2)])), {"a": 1, "b": 2})
    def test_negative_size(self):
        with self.assertRaises(ValueError):
            aggregate([("a", -1)])
    def test_bool_size(self):
        with self.assertRaises(TypeError):
            aggregate([("a", True)])
    def test_empty_target(self):
        with self.assertRaises(ValueError):
            aggregate([("", 1)])
    def test_malformed_record(self):
        with self.assertRaises(TypeError):
            aggregate([("a", 1, 2)])
