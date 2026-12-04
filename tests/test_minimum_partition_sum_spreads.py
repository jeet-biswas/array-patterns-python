import random
import unittest

from arrays.minimum_partition_sum_spreads import minimum_partition_sum_spreads


class TestMinimumPartitionSumSpreads(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_partition_sum_spreads([1, 3, 6, 7], 2), 3)

    def test_edges(self):
        self.assertEqual(minimum_partition_sum_spreads([], 0), 0)
        self.assertIsNone(minimum_partition_sum_spreads([1], 0))
        self.assertIsNone(minimum_partition_sum_spreads([1], 2))
        self.assertEqual(minimum_partition_sum_spreads([-2, 4], 2), 0)
        with self.assertRaises(ValueError): minimum_partition_sum_spreads([], -1)

    def test_against_reference(self):
        from itertools import combinations
        rng = random.Random(452)
        for _ in range(120):
            a = [rng.randrange(-8, 9) for _ in range(rng.randrange(1, 10))]
            k = rng.randrange(1, len(a)+1)
            costs = []
            for cuts in combinations(range(1, len(a)), k-1):
                edges = (0,)+cuts+(len(a),)
                costs.append(sum(max(a[l:r])-min(a[l:r]) for l, r in zip(edges, edges[1:])))
            self.assertEqual(minimum_partition_sum_spreads(a, k), min(costs))
