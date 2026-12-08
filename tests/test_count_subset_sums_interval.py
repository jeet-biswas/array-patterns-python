import random
import unittest

from arrays.count_subset_sums_interval import count_subset_sums_interval


class TestCountSubsetSumsInterval(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(count_subset_sums_interval([1, -1, 2], 0, 1), 4)

    def test_edges(self):
        self.assertEqual(count_subset_sums_interval([], 0, 0), 1)
        self.assertEqual(count_subset_sums_interval([], 1, 2), 0)
        self.assertEqual(count_subset_sums_interval([0, 0, 0], 0, 0), 8)
        with self.assertRaises(ValueError): count_subset_sums_interval([], 2, 1)

    def test_against_reference(self):
        rng = random.Random(481)
        for _ in range(100):
            a = [rng.randrange(-8, 9) for _ in range(rng.randrange(12))]
            low, high = sorted((rng.randrange(-15, 16), rng.randrange(-15, 16)))
            expected = sum(low <= sum(v for i, v in enumerate(a) if mask >> i & 1) <= high for mask in range(1 << len(a)))
            self.assertEqual(count_subset_sums_interval(a, low, high), expected)
