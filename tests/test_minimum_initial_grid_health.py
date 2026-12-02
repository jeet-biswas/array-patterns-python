import random
import unittest

from arrays.minimum_initial_grid_health import minimum_initial_grid_health


class TestMinimumInitialGridHealth(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_initial_grid_health([[-2, -3, 3], [-5, -10, 1], [10, 30, -5]]), 7)

    def test_edges(self):
        self.assertIsNone(minimum_initial_grid_health([]))
        self.assertIsNone(minimum_initial_grid_health([[], []]))
        self.assertEqual(minimum_initial_grid_health([[-7]]), 8)
        self.assertEqual(minimum_initial_grid_health([[9]]), 1)
        with self.assertRaises(ValueError): minimum_initial_grid_health([[1], []])

    def test_against_reference(self):
        rng = random.Random(391)
        for _ in range(120):
            r, c = rng.randrange(1, 5), rng.randrange(1, 5)
            g = [[rng.randrange(-8, 9) for _ in range(c)] for _ in range(r)]
            requirements = []
            def visit(i, j, total, lowest):
                total += g[i][j]
                lowest = min(lowest, total)
                if i == r-1 and j == c-1: requirements.append(max(1, 1-lowest))
                if i+1 < r: visit(i+1, j, total, lowest)
                if j+1 < c: visit(i, j+1, total, lowest)
            visit(0, 0, 0, 0)
            self.assertEqual(minimum_initial_grid_health(g), min(requirements))
