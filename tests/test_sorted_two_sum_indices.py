import random
import unittest

from arrays.sorted_two_sum_indices import sorted_two_sum_indices


class TestSortedTwoSumIndices(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(sorted_two_sum_indices([1, 2, 3, 4, 4], 5), (0, 3))

    def test_edges(self):
        self.assertIsNone(sorted_two_sum_indices([], 0))
        self.assertIsNone(sorted_two_sum_indices([2], 4))
        self.assertEqual(sorted_two_sum_indices([2, 2, 2], 4), (0, 1))

    def test_against_reference(self):
        rng = random.Random(413)
        for _ in range(150):
            a = sorted(rng.randrange(-10, 11) for _ in range(rng.randrange(30)))
            t = rng.randrange(-25, 26)
            expected = next(((i, j) for i in range(len(a)) for j in range(i+1, len(a)) if a[i]+a[j] == t), None)
            self.assertEqual(sorted_two_sum_indices(a, t), expected)
