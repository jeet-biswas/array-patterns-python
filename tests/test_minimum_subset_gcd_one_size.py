import random
import unittest

from arrays.minimum_subset_gcd_one_size import minimum_subset_gcd_one_size


class TestMinimumSubsetGcdOneSize(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_subset_gcd_one_size([6, 10, 15]), 3)

    def test_edges(self):
        self.assertIsNone(minimum_subset_gcd_one_size([]))
        self.assertIsNone(minimum_subset_gcd_one_size([0, 4, -8]))
        self.assertEqual(minimum_subset_gcd_one_size([0, -1]), 1)

    def test_against_reference(self):
        from math import gcd
        rng = random.Random(445)
        for _ in range(100):
            a = [rng.randrange(-12, 13) for _ in range(rng.randrange(10))]
            expected = min((mask.bit_count() for mask in range(1, 1 << len(a))
                            if gcd(*(v for i, v in enumerate(a) if mask >> i & 1)) == 1), default=None)
            self.assertEqual(minimum_subset_gcd_one_size(a), expected)
