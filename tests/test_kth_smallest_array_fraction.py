import random
import unittest

from arrays.kth_smallest_array_fraction import kth_smallest_array_fraction


class TestKthSmallestArrayFraction(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(kth_smallest_array_fraction([1, 2, 3, 5], 3), (2, 5))

    def test_edges(self):
        self.assertEqual(kth_smallest_array_fraction([1, 2, 4], 2), (1, 2))
        self.assertEqual(kth_smallest_array_fraction([1, 2, 4], 3), (2, 4))
        with self.assertRaises(ValueError): kth_smallest_array_fraction([], 1)
        with self.assertRaises(ValueError): kth_smallest_array_fraction([1, 1], 1)

    def test_against_reference(self):
        from fractions import Fraction
        rng = random.Random(353)
        for _ in range(150):
            a = sorted(rng.sample(range(1, 60), rng.randrange(2, 12)))
            ordered = sorted((Fraction(a[i], a[j]), a[i], a[j]) for i in range(len(a)) for j in range(i+1, len(a)))
            for k in {1, len(ordered), rng.randrange(1, len(ordered)+1)}:
                self.assertEqual(kth_smallest_array_fraction(a, k), ordered[k-1][1:])
