import random
import unittest

from arrays.longest_shared_factor_subsequence import longest_shared_factor_subsequence


class TestLongestSharedFactorSubsequence(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(longest_shared_factor_subsequence([2, 3, 6, 5, 10]), 3)

    def test_edges(self):
        self.assertEqual(longest_shared_factor_subsequence([]), 0)
        self.assertEqual(longest_shared_factor_subsequence([0, 0]), 1)
        self.assertEqual(longest_shared_factor_subsequence([-2, 0, 3]), 3)

    def test_against_reference(self):
        from math import gcd
        rng = random.Random(455)
        for _ in range(100):
            a = [rng.randrange(-8, 9) for _ in range(rng.randrange(10))]
            best = 0
            for mask in range(1 << len(a)):
                b = [v for i, v in enumerate(a) if mask >> i & 1]
                if all(gcd(b[i], b[i+1]) > 1 for i in range(len(b)-1)): best = max(best, len(b))
            self.assertEqual(longest_shared_factor_subsequence(a), best)
