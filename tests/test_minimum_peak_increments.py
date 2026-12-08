import random
import unittest

from arrays.minimum_peak_increments import minimum_peak_increments


class TestMinimumPeakIncrements(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_peak_increments([1, 1, 1, 1, 1], 2), 2)

    def test_edges(self):
        self.assertEqual(minimum_peak_increments([], 0), 0)
        self.assertIsNone(minimum_peak_increments([1, 2], 1))
        self.assertEqual(minimum_peak_increments([1, 4, 1], 1), 0)
        with self.assertRaises(ValueError): minimum_peak_increments([], -1)

    def test_against_reference(self):
        from itertools import product
        rng = random.Random(476)
        for _ in range(60):
            a = [rng.randrange(3) for _ in range(rng.randrange(2, 7))]
            k = rng.randrange(4)
            best = None
            for increments in product(range(4), repeat=max(0, len(a)-2)):
                b = a[:]
                for i, increment in enumerate(increments, 1): b[i] += increment
                if sum(b[i] > b[i-1] and b[i] > b[i+1] for i in range(1, len(b)-1)) >= k:
                    cost = sum(increments)
                    best = cost if best is None else min(best, cost)
            self.assertEqual(minimum_peak_increments(a, k), best)
