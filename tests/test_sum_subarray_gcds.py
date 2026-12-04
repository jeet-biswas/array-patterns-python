import random
import unittest

from arrays.sum_subarray_gcds import sum_subarray_gcds


class TestSumSubarrayGcds(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(sum_subarray_gcds([2, 4, 6]), 18)

    def test_edges(self):
        self.assertEqual(sum_subarray_gcds([]), 0)
        self.assertEqual(sum_subarray_gcds([0, 0]), 0)
        self.assertEqual(sum_subarray_gcds([-6, 0]), 12)

    def test_against_reference(self):
        from math import gcd
        rng = random.Random(441)
        for _ in range(140):
            a = [rng.randrange(-15, 16) for _ in range(rng.randrange(20))]
            expected = sum(gcd(*a[l:r]) for l in range(len(a)) for r in range(l+1, len(a)+1))
            self.assertEqual(sum_subarray_gcds(a), expected)
