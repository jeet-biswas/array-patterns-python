import random
import unittest

from arrays.max_sum_k_disjoint_subarrays import max_sum_k_disjoint_subarrays


class TestMaxSumKDisjointSubarrays(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(max_sum_k_disjoint_subarrays([1, 2, -5, 4, 5], 2), 12)

    def test_edges(self):
        self.assertEqual(max_sum_k_disjoint_subarrays([], 0), 0)
        self.assertEqual(max_sum_k_disjoint_subarrays([-5, -2, -3], 2), -5)
        self.assertIsNone(max_sum_k_disjoint_subarrays([1], 2))
        with self.assertRaises(ValueError): max_sum_k_disjoint_subarrays([], -1)

    def test_against_reference(self):
        from functools import lru_cache
        rng = random.Random(380)
        for _ in range(110):
            a = [rng.randrange(-6, 7) for _ in range(rng.randrange(9))]
            k = rng.randrange(5)
            @lru_cache(None)
            def solve(start, remaining):
                if remaining == 0: return 0
                candidates = []
                for i in range(start, len(a)):
                    for j in range(i+1, len(a)+1):
                        later = solve(j, remaining-1)
                        if later is not None: candidates.append(sum(a[i:j])+later)
                return max(candidates, default=None)
            self.assertEqual(max_sum_k_disjoint_subarrays(a, k), solve(0, k))
