import random
import unittest

from arrays.maximum_sum_at_least_length import maximum_sum_at_least_length


class TestMaximumSumAtLeastLength(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(maximum_sum_at_least_length([1, 2, -1, 2, -3, 2], 3), 4)

    def test_edges(self):
        self.assertIsNone(maximum_sum_at_least_length([], 1))
        self.assertEqual(maximum_sum_at_least_length([-5, -2, -3], 2), -5)
        with self.assertRaises(ValueError): maximum_sum_at_least_length([], 0)

    def test_against_reference(self):
        rng = random.Random(336)
        for _ in range(170):
            a = [rng.randrange(-10, 11) for _ in range(rng.randrange(25))]
            k = rng.randrange(1, 30)
            expected = max((sum(a[i:j]) for i in range(len(a)) for j in range(i+k, len(a)+1)), default=None)
            self.assertEqual(maximum_sum_at_least_length(a, k), expected)
