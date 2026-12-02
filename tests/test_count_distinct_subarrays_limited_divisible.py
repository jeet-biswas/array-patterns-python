import random
import unittest

from arrays.count_distinct_subarrays_limited_divisible import count_distinct_subarrays_limited_divisible


class TestCountDistinctSubarraysLimitedDivisible(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(count_distinct_subarrays_limited_divisible([2, 3, 3, 2, 2], 2, 2), 11)

    def test_edges(self):
        self.assertEqual(count_distinct_subarrays_limited_divisible([], 0, 1), 0)
        self.assertEqual(count_distinct_subarrays_limited_divisible([0, 0], 0, 2), 0)
        self.assertEqual(count_distinct_subarrays_limited_divisible([1, 1, 1], 0, 2), 3)
        with self.assertRaises(ValueError): count_distinct_subarrays_limited_divisible([], -1, 2)
        with self.assertRaises(ValueError): count_distinct_subarrays_limited_divisible([], 0, 0)

    def test_against_reference(self):
        rng = random.Random(382)
        for _ in range(150):
            a = [rng.randrange(-3, 4) for _ in range(rng.randrange(12))]
            limit, modulus = rng.randrange(4), rng.randrange(1, 5)
            expected = {tuple(a[i:j]) for i in range(len(a)) for j in range(i+1, len(a)+1)
                        if sum(x % modulus == 0 for x in a[i:j]) <= limit}
            self.assertEqual(count_distinct_subarrays_limited_divisible(a, limit, modulus), len(expected))
