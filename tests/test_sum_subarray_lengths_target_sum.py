import random
import unittest

from arrays.sum_subarray_lengths_target_sum import sum_subarray_lengths_target_sum


class TestSumSubarrayLengthsTargetSum(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(sum_subarray_lengths_target_sum([1, -1, 1], 1), 5)

    def test_edges(self):
        self.assertEqual(sum_subarray_lengths_target_sum([], 0), 0)
        self.assertEqual(sum_subarray_lengths_target_sum([0, 0, 0], 0), 10)

    def test_against_reference(self):
        rng = random.Random(435)
        for _ in range(120):
            a = [rng.randrange(-5, 6) for _ in range(rng.randrange(25))]
            target = rng.randrange(-10, 11)
            expected = sum(r-l for l in range(len(a)) for r in range(l+1, len(a)+1) if sum(a[l:r]) == target)
            self.assertEqual(sum_subarray_lengths_target_sum(a, target), expected)
