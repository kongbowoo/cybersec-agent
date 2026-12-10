import unittest
from decimal import Decimal
from ch12 import budget, cost

class ChapterTests(unittest.TestCase):
    def test_remaining_budget(self):
        self.assertEqual(budget(6000, 1000, 8192), 1192)
    def test_negative_remaining_budget(self):
        self.assertLess(budget(9000, 1000, 8192), 0)
    def test_cost(self):
        self.assertEqual(cost(6000, 1000, Decimal("2"), Decimal("8")), Decimal(".02"))
    def test_negative_tokens_rejected(self):
        with self.assertRaises(ValueError):
            budget(-1, 0, 100)
    def test_bool_token_count_rejected(self):
        with self.assertRaises(TypeError):
            budget(True, 0, 100)
    def test_non_decimal_rate_rejected(self):
        with self.assertRaises(TypeError):
            cost(1, 1, 2.0, Decimal("3"))
    def test_non_finite_rate_rejected(self):
        with self.assertRaises(ValueError):
            cost(1, 1, Decimal("NaN"), Decimal("1"))
