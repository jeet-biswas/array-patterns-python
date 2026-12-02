import random
import unittest

from arrays.maximum_rotation_hamming_distance import maximum_rotation_hamming_distance


class TestMaximumRotationHammingDistance(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(maximum_rotation_hamming_distance([1, 2, 3]), (3, 1))

    def test_edges(self):
        self.assertEqual(maximum_rotation_hamming_distance([]), (0, 0))
        self.assertEqual(maximum_rotation_hamming_distance([2, 2]), (0, 0))

    def test_against_reference(self):
        rng = random.Random(369)
        for _ in range(160):
            a = [rng.randrange(5) for _ in range(rng.randrange(1, 30))]
            scores = [sum(x != y for x, y in zip(a, a[k:]+a[:k])) for k in range(len(a))]
            self.assertEqual(maximum_rotation_hamming_distance(a), (max(scores), scores.index(max(scores))))
