import random
import unittest

from arrays.nearest_target_distances import nearest_target_distances


class TestNearestTargetDistances(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(nearest_target_distances([0, 1, 0, 0, 1], 1), [1, 0, 1, 1, 0])

    def test_edges(self):
        self.assertEqual(nearest_target_distances([], 0), [])
        self.assertEqual(nearest_target_distances([1, 2], 3), [None, None])

    def test_against_reference(self):
        rng = random.Random(404)
        for _ in range(120):
            a = [rng.randrange(5) for _ in range(rng.randrange(35))]
            target = rng.randrange(6)
            expected = [min((abs(i-j) for j, v in enumerate(a) if v == target), default=None) for i in range(len(a))]
            self.assertEqual(nearest_target_distances(a, target), expected)
