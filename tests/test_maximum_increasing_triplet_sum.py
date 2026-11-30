import random
import unittest

from arrays.maximum_increasing_triplet_sum import maximum_increasing_triplet_sum


class TestMaximumIncreasingTripletSum(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(maximum_increasing_triplet_sum([2, 5, 3, 1, 4, 9]), 16)

    def test_edges(self):
        self.assertIsNone(maximum_increasing_triplet_sum([3, 2, 1]))
        self.assertIsNone(maximum_increasing_triplet_sum([]))
        self.assertEqual(maximum_increasing_triplet_sum([-5, -3, -1]), -9)

    def test_against_reference(self):
        from itertools import combinations
        rng = random.Random(338)
        for _ in range(170):
            a = [rng.randrange(-20, 21) for _ in range(rng.randrange(25))]
            expected = max((x+y+z for x, y, z in combinations(a, 3) if x < y < z), default=None)
            self.assertEqual(maximum_increasing_triplet_sum(a), expected)
