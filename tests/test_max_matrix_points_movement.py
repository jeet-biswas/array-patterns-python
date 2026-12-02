import random
import unittest

from arrays.max_matrix_points_movement import max_matrix_points_movement


class TestMaxMatrixPointsMovement(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(max_matrix_points_movement([[1, 2, 3], [1, 5, 1], [3, 1, 1]]), 9)

    def test_edges(self):
        self.assertIsNone(max_matrix_points_movement([]))
        self.assertIsNone(max_matrix_points_movement([[], []]))
        self.assertEqual(max_matrix_points_movement([[-5], [-2]]), -7)
        with self.assertRaises(ValueError): max_matrix_points_movement([[1], []])

    def test_against_reference(self):
        from itertools import product
        rng = random.Random(384)
        for _ in range(100):
            r, c = rng.randrange(1, 5), rng.randrange(1, 5)
            g = [[rng.randrange(-5, 6) for _ in range(c)] for _ in range(r)]
            expected = max(sum(g[i][p[i]] for i in range(r))-sum(abs(p[i]-p[i-1]) for i in range(1, r))
                           for p in product(range(c), repeat=r))
            self.assertEqual(max_matrix_points_movement(g), expected)
