import random
import unittest

from arrays.longest_average_threshold_window import longest_average_threshold_window


class TestLongestAverageThresholdWindow(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(longest_average_threshold_window([1, 4, 2, 5], 3), 4)

    def test_edges(self):
        self.assertEqual(longest_average_threshold_window([], 0), 0)
        self.assertEqual(longest_average_threshold_window([1, 1], 2), 0)
        self.assertEqual(longest_average_threshold_window([-2, -2], -2), 2)

    def test_against_reference(self):
        rng = random.Random(334)
        for _ in range(180):
            a = [rng.randrange(-10, 11) for _ in range(rng.randrange(25))]
            threshold = rng.randrange(-8, 9)
            expected = max((j-i for i in range(len(a)) for j in range(i+1, len(a)+1) if sum(a[i:j]) >= threshold*(j-i)), default=0)
            self.assertEqual(longest_average_threshold_window(a, threshold), expected)
