import random
import unittest

from arrays.minimum_squared_partition_sum import minimum_squared_partition_sum


class TestMinimumSquaredPartitionSum(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_squared_partition_sum([1, 2, 3], 2), 18)

    def test_edges(self):
        self.assertEqual(minimum_squared_partition_sum([], 0), 0)
        self.assertIsNone(minimum_squared_partition_sum([1], 0))
        self.assertIsNone(minimum_squared_partition_sum([], 1))
        self.assertEqual(minimum_squared_partition_sum([5, -5], 1), 0)
        with self.assertRaises(ValueError): minimum_squared_partition_sum([], -1)

    def test_against_reference(self):
        from itertools import combinations
        rng = random.Random(454)
        for _ in range(120):
            a = [rng.randrange(-8, 9) for _ in range(rng.randrange(1, 10))]
            k = rng.randrange(1, len(a)+1)
            costs = []
            for cuts in combinations(range(1, len(a)), k-1):
                edges = (0,)+cuts+(len(a),)
                costs.append(sum(sum(a[l:r])**2 for l, r in zip(edges, edges[1:])))
            self.assertEqual(minimum_squared_partition_sum(a, k), min(costs))
