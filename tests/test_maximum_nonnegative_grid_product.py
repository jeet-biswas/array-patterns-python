import random
import unittest

from arrays.maximum_nonnegative_grid_product import maximum_nonnegative_grid_product


class TestMaximumNonnegativeGridProduct(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(maximum_nonnegative_grid_product([[1, -2, 1], [1, -2, 1], [3, -4, 1]]), 8)

    def test_edges(self):
        self.assertIsNone(maximum_nonnegative_grid_product([]))
        self.assertIsNone(maximum_nonnegative_grid_product([[], []]))
        self.assertIsNone(maximum_nonnegative_grid_product([[-1]]))
        self.assertEqual(maximum_nonnegative_grid_product([[-1, 0]]), 0)
        self.assertEqual(maximum_nonnegative_grid_product([[10**20, 10**20]]), 10**40)
        with self.assertRaises(ValueError): maximum_nonnegative_grid_product([[1], []])

    def test_against_reference(self):
        rng = random.Random(393)
        for _ in range(120):
            r, c = rng.randrange(1, 5), rng.randrange(1, 5)
            g = [[rng.randrange(-3, 4) for _ in range(c)] for _ in range(r)]
            products = []
            def visit(i, j, product):
                product *= g[i][j]
                if i == r-1 and j == c-1: products.append(product)
                if i+1 < r: visit(i+1, j, product)
                if j+1 < c: visit(i, j+1, product)
            visit(0, 0, 1)
            self.assertEqual(maximum_nonnegative_grid_product(g), max((v for v in products if v >= 0), default=None))
