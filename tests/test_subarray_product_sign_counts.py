import random
import unittest

from arrays.subarray_product_sign_counts import subarray_product_sign_counts


class TestSubarrayProductSignCounts(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(subarray_product_sign_counts([-1, 2, 0, -3]), (3, 6, 1))

    def test_edges(self):
        self.assertEqual(subarray_product_sign_counts([]), (0, 0, 0))
        self.assertEqual(subarray_product_sign_counts([0, 0]), (0, 3, 0))
        self.assertEqual(subarray_product_sign_counts([-2, -2]), (2, 0, 1))

    def test_against_reference(self):
        from math import prod
        rng = random.Random(439)
        for _ in range(140):
            a = [rng.randrange(-3, 4) for _ in range(rng.randrange(20))]
            products = [prod(a[l:r]) for l in range(len(a)) for r in range(l+1, len(a)+1)]
            expected = (sum(p < 0 for p in products), sum(p == 0 for p in products), sum(p > 0 for p in products))
            self.assertEqual(subarray_product_sign_counts(a), expected)
