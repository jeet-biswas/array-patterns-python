import random
import unittest

from arrays.sort_matrix_diagonals import sort_matrix_diagonals


class TestSortMatrixDiagonals(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(sort_matrix_diagonals([[3, 3, 1, 1], [2, 2, 1, 2], [1, 1, 1, 2]]),
                         [[1, 1, 1, 1], [1, 2, 2, 2], [1, 2, 3, 3]])

    def test_edges(self):
        self.assertEqual(sort_matrix_diagonals([]), [])
        self.assertEqual(sort_matrix_diagonals([[], []]), [[], []])
        self.assertEqual(sort_matrix_diagonals([[-2, 3]]), [[-2, 3]])
        with self.assertRaises(ValueError): sort_matrix_diagonals([[1], []])

    def test_against_reference(self):
        from collections import defaultdict
        rng = random.Random(388)
        for _ in range(100):
            r, c = rng.randrange(7), rng.randrange(7)
            g = [[rng.randrange(-9, 10) for _ in range(c)] for _ in range(r)]
            before = [row[:] for row in g]
            groups = defaultdict(list)
            for i in range(r):
                for j in range(c): groups[i-j].append((i, j))
            expected = [row[:] for row in g]
            for coordinates in groups.values():
                for (i, j), value in zip(coordinates, sorted(g[x][y] for x, y in coordinates)):
                    expected[i][j] = value
            self.assertEqual(sort_matrix_diagonals(g), expected)
            self.assertEqual(g, before)
