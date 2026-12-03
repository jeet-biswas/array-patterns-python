import random
import unittest

from arrays.max_sum_bitonic_subsequence import max_sum_bitonic_subsequence


class TestMaxSumBitonicSubsequence(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(max_sum_bitonic_subsequence([1, 4, 3, 2]), 10)

    def test_edges(self):
        self.assertIsNone(max_sum_bitonic_subsequence([]))
        self.assertIsNone(max_sum_bitonic_subsequence([1, 2, 3]))
        self.assertEqual(max_sum_bitonic_subsequence([-3, -1, -2]), -6)

    def test_against_reference(self):
        rng = random.Random(424)
        for _ in range(100):
            a = [rng.randrange(-5, 6) for _ in range(rng.randrange(10))]
            sums = []
            for mask in range(1 << len(a)):
                b = [v for i, v in enumerate(a) if mask >> i & 1]
                if any(all(b[i] < b[i+1] for i in range(p)) and all(b[i] > b[i+1] for i in range(p, len(b)-1))
                       for p in range(1, len(b)-1)): sums.append(sum(b))
            self.assertEqual(max_sum_bitonic_subsequence(a), max(sums, default=None))
