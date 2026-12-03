import random
import unittest

from arrays.count_fixed_size_subset_sums import count_fixed_size_subset_sums


class TestCountFixedSizeSubsetSums(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(count_fixed_size_subset_sums([1, 2, 2, 3], 2, 4), 2)

    def test_edges(self):
        self.assertEqual(count_fixed_size_subset_sums([], 0, 0), 1)
        self.assertEqual(count_fixed_size_subset_sums([], 0, 1), 0)
        self.assertEqual(count_fixed_size_subset_sums([0, 0, 0], 2, 0), 3)
        self.assertEqual(count_fixed_size_subset_sums([1], 2, 1), 0)
        with self.assertRaises(ValueError): count_fixed_size_subset_sums([], -1, 0)

    def test_against_reference(self):
        from itertools import combinations
        rng = random.Random(429)
        for _ in range(120):
            a = [rng.randrange(-4, 5) for _ in range(rng.randrange(12))]
            k, target = rng.randrange(6), rng.randrange(-12, 13)
            self.assertEqual(count_fixed_size_subset_sums(a, k, target), sum(sum(b) == target for b in combinations(a, k)))
