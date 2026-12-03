import random
import unittest

from arrays.dominance_pair_count import dominance_pair_count


class TestDominancePairCount(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(dominance_pair_count([1, 3, 2, 4], [1, 2, 3, 4]), 5)

    def test_edges(self):
        self.assertEqual(dominance_pair_count([], []), 0)
        self.assertEqual(dominance_pair_count([1, 1], [1, 2]), 0)
        self.assertEqual(dominance_pair_count([1, 2], [2, 2]), 0)
        with self.assertRaises(ValueError): dominance_pair_count([1], [])

    def test_against_reference(self):
        rng = random.Random(431)
        for _ in range(150):
            n = rng.randrange(35)
            a, b = [[rng.randrange(-7, 8) for _ in range(n)] for _ in range(2)]
            expected = sum(a[i] < a[j] and b[i] < b[j] for i in range(n) for j in range(i+1, n))
            self.assertEqual(dominance_pair_count(a, b), expected)
