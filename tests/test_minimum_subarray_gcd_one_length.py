import random
import unittest

from arrays.minimum_subarray_gcd_one_length import minimum_subarray_gcd_one_length


class TestMinimumSubarrayGcdOneLength(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_subarray_gcd_one_length([6, 10, 15, 7]), 2)

    def test_edges(self):
        self.assertIsNone(minimum_subarray_gcd_one_length([]))
        self.assertIsNone(minimum_subarray_gcd_one_length([0, 2, 4]))
        self.assertEqual(minimum_subarray_gcd_one_length([-1, 2]), 1)

    def test_against_reference(self):
        from math import gcd
        rng = random.Random(446)
        for _ in range(120):
            a = [rng.randrange(-12, 13) for _ in range(rng.randrange(20))]
            expected = min((r-l for l in range(len(a)) for r in range(l+1, len(a)+1) if gcd(*a[l:r]) == 1), default=None)
            self.assertEqual(minimum_subarray_gcd_one_length(a), expected)
