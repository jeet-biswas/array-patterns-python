import random
import unittest

from arrays.range_gcd_queries import range_gcd_queries


class TestRangeGcdQueries(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(range_gcd_queries([12, 18, 6, 15], [(0, 3), (1, 4), (2, 2)]), [6, 3, 0])

    def test_edges(self):
        self.assertEqual(range_gcd_queries([], [(0, 0)]), [0])
        self.assertEqual(range_gcd_queries([-6, 0], [(0, 2), (1, 2)]), [6, 0])
        with self.assertRaises(ValueError): range_gcd_queries([1], [(0, 2)])

    def test_against_reference(self):
        from math import gcd
        rng = random.Random(449)
        for _ in range(120):
            a = [rng.randrange(-50, 51) for _ in range(rng.randrange(35))]
            queries = [tuple(sorted((rng.randrange(len(a)+1), rng.randrange(len(a)+1)))) for _ in range(20)]
            self.assertEqual(range_gcd_queries(a, queries), [gcd(*a[l:r]) for l, r in queries])
