import random
import unittest

from arrays.largest_cross_sum_below import largest_cross_sum_below


class TestLargestCrossSumBelow(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(largest_cross_sum_below([1, 7, 4], [3, 8], 10), 9)

    def test_edges(self):
        self.assertIsNone(largest_cross_sum_below([], [1], 2))
        self.assertIsNone(largest_cross_sum_below([2], [3], 5))
        self.assertEqual(largest_cross_sum_below([-3], [-2], 0), -5)

    def test_against_reference(self):
        rng = random.Random(414)
        for _ in range(120):
            a, b = [[rng.randrange(-10, 11) for _ in range(rng.randrange(20))] for _ in range(2)]
            bound = rng.randrange(-20, 21)
            expected = max((x+y for x in a for y in b if x+y < bound), default=None)
            self.assertEqual(largest_cross_sum_below(a, b, bound), expected)
