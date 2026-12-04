import random
import unittest

from arrays.minimum_median_adjustment_cost import minimum_median_adjustment_cost


class TestMinimumMedianAdjustmentCost(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_median_adjustment_cost([1, 2, 5, 8], 3), 2)

    def test_edges(self):
        self.assertIsNone(minimum_median_adjustment_cost([], 0))
        self.assertEqual(minimum_median_adjustment_cost([-5], 2), 7)
        self.assertEqual(minimum_median_adjustment_cost([1, 2], 5), 3)

    def test_against_reference(self):
        from itertools import product
        rng = random.Random(459)
        for _ in range(70):
            a = [rng.randrange(-2, 3) for _ in range(rng.randrange(1, 5))]
            target = rng.randrange(-2, 3)
            # Each changed coordinate need only move to target; retaining its old value is the other choice.
            expected = min(sum(abs(x-y) for x, y in zip(a, b))
                           for b in product(*(tuple({v, target}) for v in a))
                           if sorted(b)[len(b)//2] == target)
            self.assertEqual(minimum_median_adjustment_cost(a, target), expected)
