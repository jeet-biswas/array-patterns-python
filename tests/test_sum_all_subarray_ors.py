import random
import unittest

from arrays.sum_all_subarray_ors import sum_all_subarray_ors


class TestSumAllSubarrayOrs(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(sum_all_subarray_ors([1, 2, 3]), 15)

    def test_edges(self):
        self.assertEqual(sum_all_subarray_ors([]), 0)
        self.assertEqual(sum_all_subarray_ors([0, 0]), 0)
        with self.assertRaises(ValueError): sum_all_subarray_ors([-1])

    def test_against_reference(self):
        from functools import reduce
        from operator import or_
        rng = random.Random(366)
        for _ in range(160):
            a = [rng.randrange(128) for _ in range(rng.randrange(25))]
            expected = sum(reduce(or_, a[i:j]) for i in range(len(a)) for j in range(i+1, len(a)+1))
            self.assertEqual(sum_all_subarray_ors(a), expected)
