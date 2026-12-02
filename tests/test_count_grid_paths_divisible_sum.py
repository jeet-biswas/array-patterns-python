import random
import unittest

from arrays.count_grid_paths_divisible_sum import count_grid_paths_divisible_sum


class TestCountGridPathsDivisibleSum(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(count_grid_paths_divisible_sum([[5, 2, 4], [3, 0, 5], [0, 7, 2]], 3), 2)

    def test_edges(self):
        self.assertEqual(count_grid_paths_divisible_sum([], 1), 0)
        self.assertEqual(count_grid_paths_divisible_sum([[], []], 1), 0)
        self.assertEqual(count_grid_paths_divisible_sum([[-6]], 3), 1)
        self.assertEqual(count_grid_paths_divisible_sum([[0, 0], [0, 0]], 1), 2)
        with self.assertRaises(ValueError): count_grid_paths_divisible_sum([], 0)
        with self.assertRaises(ValueError): count_grid_paths_divisible_sum([[1], []], 2)

    def test_against_reference(self):
        rng = random.Random(392)
        for _ in range(120):
            r, c, k = rng.randrange(1, 5), rng.randrange(1, 5), rng.randrange(1, 7)
            g = [[rng.randrange(-6, 7) for _ in range(c)] for _ in range(r)]
            def visit(i, j, total):
                total += g[i][j]
                if i == r-1 and j == c-1: return int(total % k == 0)
                return (visit(i+1, j, total) if i+1 < r else 0)+(visit(i, j+1, total) if j+1 < c else 0)
            self.assertEqual(count_grid_paths_divisible_sum(g, k), visit(0, 0, 0))
