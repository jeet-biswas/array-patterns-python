import random
import unittest

from arrays.max_sum_alternating_parity_subsequence import max_sum_alternating_parity_subsequence


class TestMaxSumAlternatingParitySubsequence(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(max_sum_alternating_parity_subsequence([2, 4, 3, 6, 5]), 18)

    def test_edges(self):
        self.assertIsNone(max_sum_alternating_parity_subsequence([]))
        self.assertEqual(max_sum_alternating_parity_subsequence([-2, -3, -4]), -2)
        self.assertEqual(max_sum_alternating_parity_subsequence([2, 4, 8]), 8)

    def test_against_reference(self):
        rng = random.Random(428)
        for _ in range(100):
            a = [rng.randrange(-7, 8) for _ in range(rng.randrange(10))]
            sums = []
            for mask in range(1, 1 << len(a)):
                b = [v for i, v in enumerate(a) if mask >> i & 1]
                if all((b[i]-b[i-1]) % 2 for i in range(1, len(b))): sums.append(sum(b))
            self.assertEqual(max_sum_alternating_parity_subsequence(a), max(sums, default=None))
