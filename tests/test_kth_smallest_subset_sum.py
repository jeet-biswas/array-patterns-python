import random
import unittest

from arrays.kth_smallest_subset_sum import kth_smallest_subset_sum


class TestKthSmallestSubsetSum(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(kth_smallest_subset_sum([1, 2, 3], 5), 3)

    def test_edges(self):
        self.assertEqual(kth_smallest_subset_sum([], 1), 0)
        self.assertEqual(kth_smallest_subset_sum([0, 0], 4), 0)
        for a, k in (([], 0), ([], 2), ([-1], 1)):
            with self.assertRaises(ValueError): kth_smallest_subset_sum(a, k)

    def test_against_reference(self):
        rng = random.Random(482)
        for _ in range(120):
            a = [rng.randrange(8) for _ in range(rng.randrange(10))]
            sums = sorted(sum(v for i, v in enumerate(a) if mask >> i & 1) for mask in range(1 << len(a)))
            k = rng.randrange(1, len(sums)+1)
            self.assertEqual(kth_smallest_subset_sum(a, k), sums[k-1])
