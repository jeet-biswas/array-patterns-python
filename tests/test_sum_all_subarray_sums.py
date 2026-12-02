import random
import unittest

from arrays.sum_all_subarray_sums import sum_all_subarray_sums


class TestSumAllSubarraySums(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(sum_all_subarray_sums([1, 2, 3]), 20)

    def test_edges(self):
        self.assertEqual(sum_all_subarray_sums([]), 0)
        self.assertEqual(sum_all_subarray_sums([-1, 1]), 0)

    def test_against_reference(self):
        rng = random.Random(363)
        for _ in range(180):
            a = [rng.randrange(-10, 11) for _ in range(rng.randrange(30))]
            self.assertEqual(sum_all_subarray_sums(a), sum(sum(a[i:j]) for i in range(len(a)) for j in range(i+1, len(a)+1)))
