import random
import unittest

from arrays.longest_binary_matrix_line import longest_binary_matrix_line


class TestLongestBinaryMatrixLine(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(longest_binary_matrix_line([[0, 0, 1], [0, 1, 0], [1, 0, 0]]), 3)

    def test_edges(self):
        self.assertEqual(longest_binary_matrix_line([]), 0)
        self.assertEqual(longest_binary_matrix_line([[], []]), 0)
        self.assertEqual(longest_binary_matrix_line([[1, 0, 1]]), 1)
        self.assertEqual(longest_binary_matrix_line([[1], [1], [1]]), 3)
        with self.assertRaises(ValueError): longest_binary_matrix_line([[1], []])
        with self.assertRaises(ValueError): longest_binary_matrix_line([[2]])

    def test_against_reference(self):
        rng = random.Random(395)
        for _ in range(120):
            r, c = rng.randrange(1, 7), rng.randrange(1, 7)
            g = [[rng.randrange(2) for _ in range(c)] for _ in range(r)]
            best = 0
            for i in range(r):
                for j in range(c):
                    for di, dj in ((0, 1), (1, 0), (1, 1), (1, -1)):
                        x, y, run = i, j, 0
                        while 0 <= x < r and 0 <= y < c and g[x][y]:
                            run += 1
                            x, y = x+di, y+dj
                        best = max(best, run)
            self.assertEqual(longest_binary_matrix_line(g), best)
