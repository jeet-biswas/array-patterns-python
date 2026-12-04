import random
import unittest

from arrays.maximum_sum_k_min_length_windows import maximum_sum_k_min_length_windows


class TestMaximumSumKMinLengthWindows(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(maximum_sum_k_min_length_windows([1, 2, -10, 4, 5], 2, 2), 12)

    def test_edges(self):
        self.assertEqual(maximum_sum_k_min_length_windows([], 0, 1), 0)
        self.assertIsNone(maximum_sum_k_min_length_windows([1, 2], 2, 2))
        self.assertEqual(maximum_sum_k_min_length_windows([-5, -2, -3], 1, 2), -5)
        with self.assertRaises(ValueError): maximum_sum_k_min_length_windows([], 0, 0)
        with self.assertRaises(ValueError): maximum_sum_k_min_length_windows([], -1, 1)

    def test_against_reference(self):
        from functools import lru_cache
        rng = random.Random(453)
        for _ in range(100):
            a = [rng.randrange(-6, 7) for _ in range(rng.randrange(10))]
            k, minimum = rng.randrange(4), rng.randrange(1, 4)
            @lru_cache(None)
            def solve(start, remaining):
                if remaining == 0: return 0
                scores = []
                for l in range(start, len(a)):
                    for r in range(l+minimum, len(a)+1):
                        rest = solve(r, remaining-1)
                        if rest is not None: scores.append(sum(a[l:r])+rest)
                return max(scores, default=None)
            self.assertEqual(maximum_sum_k_min_length_windows(a, k, minimum), solve(0, k))
