import random
import unittest

from arrays.count_all_one_submatrices import count_all_one_submatrices


class TestCountAllOneSubmatrices(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(count_all_one_submatrices([[1, 0, 1], [1, 1, 0], [1, 1, 0]]), 13)

    def test_edges(self):
        self.assertEqual(count_all_one_submatrices([]), 0)
        self.assertEqual(count_all_one_submatrices([[], []]), 0)
        self.assertEqual(count_all_one_submatrices([[1, 1], [1, 1]]), 9)
        self.assertEqual(count_all_one_submatrices([[0]]), 0)
        with self.assertRaises(ValueError): count_all_one_submatrices([[1], []])
        with self.assertRaises(ValueError): count_all_one_submatrices([[3]])

    def test_against_reference(self):
        rng = random.Random(394)
        for _ in range(100):
            r, c = rng.randrange(1, 6), rng.randrange(1, 6)
            g = [[rng.randrange(2) for _ in range(c)] for _ in range(r)]
            expected = sum(all(g[i][j] for i in range(top, bottom+1) for j in range(left, right+1))
                           for top in range(r) for bottom in range(top, r)
                           for left in range(c) for right in range(left, c))
            self.assertEqual(count_all_one_submatrices(g), expected)
