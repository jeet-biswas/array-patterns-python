import random
import unittest

from arrays.minimum_falling_path_different_columns import minimum_falling_path_different_columns


class TestMinimumFallingPathDifferentColumns(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_falling_path_different_columns([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), 13)

    def test_edges(self):
        self.assertIsNone(minimum_falling_path_different_columns([]))
        self.assertIsNone(minimum_falling_path_different_columns([[], []]))
        self.assertIsNone(minimum_falling_path_different_columns([[1], [2]]))
        self.assertEqual(minimum_falling_path_different_columns([[-3]]), -3)
        self.assertEqual(minimum_falling_path_different_columns([[2, 2], [1, 1]]), 3)
        with self.assertRaises(ValueError): minimum_falling_path_different_columns([[1], []])

    def test_against_reference(self):
        from itertools import product
        rng = random.Random(385)
        for _ in range(100):
            r, c = rng.randrange(1, 5), rng.randrange(1, 5)
            g = [[rng.randrange(-5, 6) for _ in range(c)] for _ in range(r)]
            expected = min((sum(g[i][p[i]] for i in range(r)) for p in product(range(c), repeat=r)
                            if all(p[i] != p[i-1] for i in range(1, r))), default=None)
            self.assertEqual(minimum_falling_path_different_columns(g), expected)
