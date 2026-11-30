import random
import unittest

from arrays.minimum_product_pair import minimum_product_pair


class TestMinimumProductPair(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_product_pair([-10, -3, 2, 5]), -50)

    def test_edges(self):
        self.assertEqual(minimum_product_pair([-5, -4, -2]), 8)
        self.assertEqual(minimum_product_pair([3, 3]), 9)
        with self.assertRaises(ValueError): minimum_product_pair([1])

    def test_against_reference(self):
        from itertools import combinations
        rng = random.Random(339)
        for _ in range(180):
            a = [rng.randrange(-30, 31) for _ in range(rng.randrange(2, 35))]
            self.assertEqual(minimum_product_pair(a), min(x*y for x, y in combinations(a, 2)))
