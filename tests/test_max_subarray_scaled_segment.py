import random
import unittest

from arrays.max_subarray_scaled_segment import max_subarray_scaled_segment


class TestMaxSubarrayScaledSegment(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(max_subarray_scaled_segment([1, -2, -3, 4], -1), 10)

    def test_edges(self):
        self.assertIsNone(max_subarray_scaled_segment([], 2))
        self.assertEqual(max_subarray_scaled_segment([-5], 0), 0)
        self.assertEqual(max_subarray_scaled_segment([-2, -3], 1), -2)

    def test_against_reference(self):
        rng = random.Random(357)
        for _ in range(110):
            a = [rng.randrange(-5, 6) for _ in range(rng.randrange(1, 9))]
            factor = rng.randrange(-3, 4)
            expected = max(sum(a[i:j])+(factor-1)*sum(a[left:right]) for i in range(len(a)) for j in range(i+1, len(a)+1) for left in range(i, j+1) for right in range(left, j+1))
            self.assertEqual(max_subarray_scaled_segment(a, factor), expected)
