import random
import unittest

from arrays.max_sum_two_windows_gap import max_sum_two_windows_gap


class TestMaxSumTwoWindowsGap(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(max_sum_two_windows_gap([5, 2, -9, 4, 6], 2, 2, 1), 17)

    def test_edges(self):
        self.assertIsNone(max_sum_two_windows_gap([1, 2], 1, 1, 1))
        self.assertEqual(max_sum_two_windows_gap([-3, -2], 1, 1, 0), -5)
        with self.assertRaises(ValueError): max_sum_two_windows_gap([], 0, 1, 0)
        with self.assertRaises(ValueError): max_sum_two_windows_gap([], 1, 1, -1)

    def test_against_reference(self):
        rng = random.Random(475)
        for _ in range(130):
            a = [rng.randrange(-8, 9) for _ in range(rng.randrange(14))]
            p, q, gap = rng.randrange(1, 5), rng.randrange(1, 5), rng.randrange(4)
            expected = max((sum(a[i:i+p])+sum(a[j:j+q]) for i in range(len(a)-p+1) for j in range(len(a)-q+1)
                            if i+p+gap <= j or j+q+gap <= i), default=None)
            self.assertEqual(max_sum_two_windows_gap(a, p, q, gap), expected)
