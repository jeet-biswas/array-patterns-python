import random
import unittest

from arrays.maximum_window_minimums import maximum_window_minimums


class TestMaximumWindowMinimums(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(maximum_window_minimums([10, 20, 30, 50, 10, 70, 30]), [70, 30, 20, 10, 10, 10, 10])

    def test_edges(self):
        self.assertEqual(maximum_window_minimums([]), [])
        self.assertEqual(maximum_window_minimums([-2, -5]), [-2, -5])

    def test_against_reference(self):
        rng = random.Random(371)
        for _ in range(160):
            a = [rng.randrange(-15, 16) for _ in range(rng.randrange(30))]
            expected = [max(min(a[i:i+k]) for i in range(len(a)-k+1)) for k in range(1, len(a)+1)]
            self.assertEqual(maximum_window_minimums(a), expected)
