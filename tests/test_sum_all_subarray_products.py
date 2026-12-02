import random
import unittest

from arrays.sum_all_subarray_products import sum_all_subarray_products


class TestSumAllSubarrayProducts(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(sum_all_subarray_products([1, 2, 3]), 20)

    def test_edges(self):
        self.assertEqual(sum_all_subarray_products([]), 0)
        self.assertEqual(sum_all_subarray_products([-2, 0, 3]), 1)

    def test_against_reference(self):
        from math import prod
        rng = random.Random(364)
        for _ in range(170):
            a = [rng.randrange(-4, 5) for _ in range(rng.randrange(20))]
            self.assertEqual(sum_all_subarray_products(a), sum(prod(a[i:j]) for i in range(len(a)) for j in range(i+1, len(a)+1)))
