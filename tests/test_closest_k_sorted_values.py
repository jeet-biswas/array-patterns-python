import random
import unittest

from arrays.closest_k_sorted_values import closest_k_sorted_values


class TestClosestKSortedValues(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(closest_k_sorted_values([1, 2, 3, 4, 5], 3, 4), [1, 2, 3, 4])

    def test_edges(self):
        self.assertEqual(closest_k_sorted_values([], 0, 0), [])
        self.assertEqual(closest_k_sorted_values([1, 1, 2], 9, 2), [1, 2])
        with self.assertRaises(ValueError): closest_k_sorted_values([], 0, 1)

    def test_against_reference(self):
        rng = random.Random(412)
        for _ in range(150):
            a = sorted(rng.randrange(-15, 16) for _ in range(rng.randrange(35)))
            t, k = rng.randrange(-30, 31), rng.randrange(len(a)+1)
            expected = sorted(sorted(a, key=lambda v: (abs(v-t), v))[:k])
            self.assertEqual(closest_k_sorted_values(a, t, k), expected)
