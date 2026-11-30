import random
import unittest

from arrays.sliding_position_weighted_sums import sliding_position_weighted_sums


class TestSlidingPositionWeightedSums(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(sliding_position_weighted_sums([1, 2, 3, 4], 3), [14, 20])

    def test_edges(self):
        self.assertEqual(sliding_position_weighted_sums([], 1), [])
        self.assertEqual(sliding_position_weighted_sums([-2, 3], 1), [-2, 3])
        with self.assertRaises(ValueError): sliding_position_weighted_sums([], 0)

    def test_against_reference(self):
        rng = random.Random(328)
        for _ in range(160):
            a = [rng.randrange(-10, 11) for _ in range(rng.randrange(30))]
            width = rng.randrange(1, 35)
            expected = [sum((j+1)*a[i+j] for j in range(width)) for i in range(len(a)-width+1)]
            self.assertEqual(sliding_position_weighted_sums(a, width), expected)
