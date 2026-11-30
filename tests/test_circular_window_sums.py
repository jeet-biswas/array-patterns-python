import random
import unittest

from arrays.circular_window_sums import circular_window_sums


class TestCircularWindowSums(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(circular_window_sums([1, 2, 3, 4], 2), [3, 5, 7, 5])

    def test_edges(self):
        self.assertEqual(circular_window_sums([], 0), [])
        self.assertEqual(circular_window_sums([1, 2], 0), [0, 0])
        with self.assertRaises(ValueError): circular_window_sums([1], 2)

    def test_against_reference(self):
        rng = random.Random(327)
        for _ in range(160):
            a = [rng.randrange(-10, 11) for _ in range(rng.randrange(25))]
            width = rng.randrange(len(a)+1)
            expected = [sum(a[(i+j) % len(a)] for j in range(width)) for i in range(len(a))]
            self.assertEqual(circular_window_sums(a, width), expected)
