import random
import unittest

from arrays.count_pairs_difference_interval import count_pairs_difference_interval


class TestCountPairsDifferenceInterval(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(count_pairs_difference_interval([1, 3, 3, 6], 2, 3), 4)

    def test_edges(self):
        self.assertEqual(count_pairs_difference_interval([], 0, 1), 0)
        self.assertEqual(count_pairs_difference_interval([2, 2, 2], 0, 0), 3)
        with self.assertRaises(ValueError): count_pairs_difference_interval([], -1, 2)
        with self.assertRaises(ValueError): count_pairs_difference_interval([], 3, 2)

    def test_against_reference(self):
        rng = random.Random(460)
        for _ in range(140):
            a = [rng.randrange(-20, 21) for _ in range(rng.randrange(30))]
            low, high = sorted((rng.randrange(20), rng.randrange(20)))
            expected = sum(low <= abs(a[i]-a[j]) <= high for i in range(len(a)) for j in range(i+1, len(a)))
            self.assertEqual(count_pairs_difference_interval(a, low, high), expected)
