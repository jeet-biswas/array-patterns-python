import random
import unittest

from arrays.minimum_cost_increasing_triplet import minimum_cost_increasing_triplet


class TestMinimumCostIncreasingTriplet(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_cost_increasing_triplet([1, 3, 2, 4], [5, 9, 1, 2]), 8)

    def test_edges(self):
        self.assertIsNone(minimum_cost_increasing_triplet([], []))
        self.assertIsNone(minimum_cost_increasing_triplet([3, 2, 1], [1, 1, 1]))
        with self.assertRaises(ValueError): minimum_cost_increasing_triplet([1], [])

    def test_against_reference(self):
        from itertools import combinations
        rng = random.Random(426)
        for _ in range(120):
            a = [rng.randrange(-4, 5) for _ in range(rng.randrange(15))]
            costs = [rng.randrange(-8, 9) for _ in a]
            expected = min((costs[i]+costs[j]+costs[k] for i, j, k in combinations(range(len(a)), 3)
                            if a[i] < a[j] < a[k]), default=None)
            self.assertEqual(minimum_cost_increasing_triplet(a, costs), expected)
