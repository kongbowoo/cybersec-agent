import unittest
from ch08 import timed, count, samples

class ChapterTests(unittest.TestCase):
    def test_count(self):
        self.assertEqual(count(samples()), 2)
    def test_metadata_preserved(self):
        self.assertEqual(count.__name__, "count")
    def test_generator_is_single_pass(self):
        values = samples()
        self.assertEqual(list(values), [50, 100, 200])
        self.assertEqual(list(values), [])
    def test_exception_propagates(self):
        @timed
        def fail():
            raise RuntimeError("expected")
        with self.assertRaises(RuntimeError):
            fail()
    def test_empty_generator(self):
        self.assertEqual(count(iter(())), 0)
