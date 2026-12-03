import random
import unittest

from arrays.minimum_cross_array_difference import minimum_cross_array_difference


class TestMinimumCrossArrayDifference(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_cross_array_difference([1, 8, 15], [4, 12, 20]), 3)

    def test_edges(self):
        self.assertIsNone(minimum_cross_array_difference([], [0]))
        self.assertEqual(minimum_cross_array_difference([-2, 4], [-2]), 0)

    def test_against_reference(self):
        rng = random.Random(415)
        for _ in range(120):
            a, b = [[rng.randrange(-20, 21) for _ in range(rng.randrange(25))] for _ in range(2)]
            self.assertEqual(minimum_cross_array_difference(a, b), min((abs(x-y) for x in a for y in b), default=None))
