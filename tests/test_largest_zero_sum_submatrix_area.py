import random
import unittest

from arrays.largest_zero_sum_submatrix_area import largest_zero_sum_submatrix_area


class TestLargestZeroSumSubmatrixArea(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(largest_zero_sum_submatrix_area([[1, -1, 2], [-1, 1, 3]]), 4)

    def test_edges(self):
        self.assertEqual(largest_zero_sum_submatrix_area([]), 0)
        self.assertEqual(largest_zero_sum_submatrix_area([[], []]), 0)
        self.assertEqual(largest_zero_sum_submatrix_area([[1, 2], [3, 4]]), 0)
        self.assertEqual(largest_zero_sum_submatrix_area([[0, 0], [0, 0]]), 4)
        with self.assertRaises(ValueError): largest_zero_sum_submatrix_area([[1], []])

    def test_against_reference(self):
        rng = random.Random(396)
        for _ in range(120):
            r, c = rng.randrange(1, 6), rng.randrange(1, 6)
            g = [[rng.randrange(-3, 4) for _ in range(c)] for _ in range(r)]
            before = [row[:] for row in g]
            best = 0
            for top in range(r):
                for bottom in range(top, r):
                    for left in range(c):
                        for right in range(left, c):
                            if sum(g[i][j] for i in range(top, bottom+1) for j in range(left, right+1)) == 0:
                                best = max(best, (bottom-top+1)*(right-left+1))
            self.assertEqual(largest_zero_sum_submatrix_area(g), best)
            self.assertEqual(g, before)
