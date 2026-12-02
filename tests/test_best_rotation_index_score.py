import random
import unittest

from arrays.best_rotation_index_score import best_rotation_index_score


class TestBestRotationIndexScore(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(best_rotation_index_score([2, 3, 1, 4, 0]), 3)

    def test_edges(self):
        self.assertEqual(best_rotation_index_score([]), 0)
        self.assertEqual(best_rotation_index_score([0, 0, 0]), 0)
        with self.assertRaises(ValueError): best_rotation_index_score([1])

    def test_against_reference(self):
        rng = random.Random(370)
        for _ in range(180):
            n = rng.randrange(1, 35)
            a = [rng.randrange(n) for _ in range(n)]
            scores = [sum(value <= i for i, value in enumerate(a[k:]+a[:k])) for k in range(n)]
            self.assertEqual(best_rotation_index_score(a), scores.index(max(scores)))
