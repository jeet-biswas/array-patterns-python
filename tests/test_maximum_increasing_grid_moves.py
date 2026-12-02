import random
import unittest

from arrays.maximum_increasing_grid_moves import maximum_increasing_grid_moves


class TestMaximumIncreasingGridMoves(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(maximum_increasing_grid_moves([[2, 4, 3, 5], [5, 4, 9, 3], [3, 4, 2, 11], [10, 9, 13, 15]]), 3)

    def test_edges(self):
        self.assertEqual(maximum_increasing_grid_moves([]), 0)
        self.assertEqual(maximum_increasing_grid_moves([[], []]), 0)
        self.assertEqual(maximum_increasing_grid_moves([[1, 1, 1]]), 0)
        self.assertEqual(maximum_increasing_grid_moves([[-3, -2, -1]]), 2)
        with self.assertRaises(ValueError): maximum_increasing_grid_moves([[1], []])

    def test_against_reference(self):
        from functools import lru_cache
        rng = random.Random(390)
        for _ in range(120):
            r, c = rng.randrange(1, 7), rng.randrange(1, 7)
            g = [[rng.randrange(-5, 6) for _ in range(c)] for _ in range(r)]
            @lru_cache(None)
            def visit(i, j):
                return max([0]+[1+visit(ni, j+1) for ni in (i-1, i, i+1)
                                if 0 <= ni < r and j+1 < c and g[ni][j+1] > g[i][j]])
            self.assertEqual(maximum_increasing_grid_moves(g), max(visit(i, 0) for i in range(r)))
