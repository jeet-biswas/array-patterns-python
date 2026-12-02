import random
import unittest

from arrays.sum_all_subarray_ands import sum_all_subarray_ands


class TestSumAllSubarrayAnds(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(sum_all_subarray_ands([1, 2, 3]), 8)

    def test_edges(self):
        self.assertEqual(sum_all_subarray_ands([]), 0)
        self.assertEqual(sum_all_subarray_ands([7, 7]), 21)
        with self.assertRaises(ValueError): sum_all_subarray_ands([-1])

    def test_against_reference(self):
        from functools import reduce
        from operator import and_
        rng = random.Random(367)
        for _ in range(160):
            a = [rng.randrange(128) for _ in range(rng.randrange(25))]
            expected = sum(reduce(and_, a[i:j]) for i in range(len(a)) for j in range(i+1, len(a)+1))
            self.assertEqual(sum_all_subarray_ands(a), expected)
