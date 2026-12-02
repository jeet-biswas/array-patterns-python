import random
import unittest

from arrays.minimum_trimmed_partition_cost import minimum_trimmed_partition_cost


class TestMinimumTrimmedPartitionCost(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_trimmed_partition_cost([1, 2, 1, 2, 1, 3, 3], 2), 8)

    def test_edges(self):
        self.assertEqual(minimum_trimmed_partition_cost([], 2), 0)
        self.assertEqual(minimum_trimmed_partition_cost([1, 1, 1], 0), 0)
        self.assertEqual(minimum_trimmed_partition_cost([-1, -1], 5), 7)
        with self.assertRaises(ValueError): minimum_trimmed_partition_cost([], -1)

    def test_against_reference(self):
        from collections import Counter
        rng = random.Random(381)
        for _ in range(120):
            a = [rng.randrange(-2, 3) for _ in range(rng.randrange(9))]
            base = rng.randrange(6)
            costs = []
            for mask in range(1 << max(0, len(a)-1)):
                cuts = [0]+[i for i in range(1, len(a)) if mask >> (i-1) & 1]+[len(a)]
                cost = 0
                for l, r in zip(cuts, cuts[1:]):
                    if l < r: cost += base+sum(c for c in Counter(a[l:r]).values() if c > 1)
                costs.append(cost)
            self.assertEqual(minimum_trimmed_partition_cost(a, base), min(costs))
