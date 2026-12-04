import random
import unittest

from arrays.sum_subarray_lcms import sum_subarray_lcms


class TestSumSubarrayLcms(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(sum_subarray_lcms([2, 3, 4]), 39)

    def test_edges(self):
        self.assertEqual(sum_subarray_lcms([]), 0)
        self.assertEqual(sum_subarray_lcms([-2, 0, 3]), 5)

    def test_against_reference(self):
        from math import lcm
        rng = random.Random(442)
        for _ in range(120):
            a = [rng.randrange(-8, 9) for _ in range(rng.randrange(18))]
            expected = sum(lcm(*a[l:r]) for l in range(len(a)) for r in range(l+1, len(a)+1))
            self.assertEqual(sum_subarray_lcms(a), expected)
