import random
import unittest

from arrays.maximum_fixed_window_average import maximum_fixed_window_average


class TestMaximumFixedWindowAverage(unittest.TestCase):
    def test_examples(self):
        from fractions import Fraction
        self.assertEqual(maximum_fixed_window_average([1, 12, -5, -6, 50, 3], 4), Fraction(51, 4))

    def test_edges(self):
        from fractions import Fraction
        self.assertIsNone(maximum_fixed_window_average([], 1))
        self.assertEqual(maximum_fixed_window_average([10**40, 1, 1], 3), Fraction(10**40+2, 3))
        with self.assertRaises(ValueError): maximum_fixed_window_average([], 0)

    def test_against_reference(self):
        from fractions import Fraction
        rng = random.Random(335)
        for _ in range(160):
            a = [rng.randrange(-30, 31) for _ in range(rng.randrange(35))]
            width = rng.randrange(1, 40)
            expected = max((Fraction(sum(a[i:i+width]), width) for i in range(len(a)-width+1)), default=None)
            self.assertEqual(maximum_fixed_window_average(a, width), expected)
