import random
import unittest

from arrays.maximum_sum_exact_negations import maximum_sum_exact_negations


class TestMaximumSumExactNegations(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(maximum_sum_exact_negations([3, -1, 0, 2], 3), 6)
        self.assertEqual(maximum_sum_exact_negations([4, 2, 3], 1), 5)

    def test_edges(self):
        self.assertEqual(maximum_sum_exact_negations([], 0), 0)
        self.assertEqual(maximum_sum_exact_negations([-2], 2), -2)
        with self.assertRaises(ValueError): maximum_sum_exact_negations([], 1)
        with self.assertRaises(ValueError): maximum_sum_exact_negations([1], -1)

    def test_against_reference(self):
        rng = random.Random(348)
        for _ in range(130):
            a = [rng.randrange(-6, 7) for _ in range(rng.randrange(1, 7))]
            k = rng.randrange(7)
            states = {tuple(sorted(a))}
            for _ in range(k):
                states = {tuple(sorted(s[:i]+(-s[i],)+s[i+1:])) for s in states for i in range(len(s))}
            self.assertEqual(maximum_sum_exact_negations(a, k), max(map(sum, states)))
