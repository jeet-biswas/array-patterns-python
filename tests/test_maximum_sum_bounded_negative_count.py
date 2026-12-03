import random
import unittest

from arrays.maximum_sum_bounded_negative_count import maximum_sum_bounded_negative_count


class TestMaximumSumBoundedNegativeCount(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(maximum_sum_bounded_negative_count([4, -2, 5, -1, 6], 1), 10)

    def test_edges(self):
        self.assertIsNone(maximum_sum_bounded_negative_count([], 0))
        self.assertIsNone(maximum_sum_bounded_negative_count([-2, -1], 0))
        self.assertEqual(maximum_sum_bounded_negative_count([-2, -1], 1), -1)
        self.assertEqual(maximum_sum_bounded_negative_count([0], 0), 0)
        with self.assertRaises(ValueError): maximum_sum_bounded_negative_count([], -1)

    def test_against_reference(self):
        rng = random.Random(436)
        for _ in range(150):
            a = [rng.randrange(-6, 7) for _ in range(rng.randrange(20))]
            limit = rng.randrange(5)
            expected = max((sum(a[l:r]) for l in range(len(a)) for r in range(l+1, len(a)+1)
                            if sum(v < 0 for v in a[l:r]) <= limit), default=None)
            self.assertEqual(maximum_sum_bounded_negative_count(a, limit), expected)
