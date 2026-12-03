import random
import unittest

from arrays.kth_missing_nonnegative import kth_missing_nonnegative


class TestKthMissingNonnegative(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(kth_missing_nonnegative([0, 2, 4, 7], 3), 5)

    def test_edges(self):
        self.assertEqual(kth_missing_nonnegative([], 1), 0)
        self.assertEqual(kth_missing_nonnegative([0, 1, 2], 2), 4)
        with self.assertRaises(ValueError): kth_missing_nonnegative([], 0)

    def test_against_reference(self):
        rng = random.Random(410)
        for _ in range(120):
            a = sorted(rng.sample(range(60), rng.randrange(40)))
            k = rng.randrange(1, 30)
            expected = [v for v in range(100) if v not in a][k-1]
            self.assertEqual(kth_missing_nonnegative(a, k), expected)
