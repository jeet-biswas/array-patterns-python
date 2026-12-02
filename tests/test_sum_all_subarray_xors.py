import random
import unittest

from arrays.sum_all_subarray_xors import sum_all_subarray_xors


class TestSumAllSubarrayXors(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(sum_all_subarray_xors([1, 2, 3]), 10)

    def test_edges(self):
        self.assertEqual(sum_all_subarray_xors([]), 0)
        self.assertEqual(sum_all_subarray_xors([0, 0]), 0)
        with self.assertRaises(ValueError): sum_all_subarray_xors([-1])

    def test_against_reference(self):
        from functools import reduce
        from operator import xor
        rng = random.Random(365)
        for _ in range(160):
            a = [rng.randrange(128) for _ in range(rng.randrange(25))]
            expected = sum(reduce(xor, a[i:j]) for i in range(len(a)) for j in range(i+1, len(a)+1))
            self.assertEqual(sum_all_subarray_xors(a), expected)
