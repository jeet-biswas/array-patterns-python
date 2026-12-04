import random
import unittest

from arrays.count_subsets_gcd_target import count_subsets_gcd_target


class TestCountSubsetsGcdTarget(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(count_subsets_gcd_target([2, 4, 6], 2), 5)

    def test_edges(self):
        self.assertEqual(count_subsets_gcd_target([], 0), 0)
        self.assertEqual(count_subsets_gcd_target([0, 0, 0], 0), 7)
        self.assertEqual(count_subsets_gcd_target([-2, 0], 2), 2)
        with self.assertRaises(ValueError): count_subsets_gcd_target([], -1)

    def test_against_reference(self):
        from math import gcd
        rng = random.Random(444)
        for _ in range(100):
            a = [rng.randrange(-8, 9) for _ in range(rng.randrange(10))]
            target = rng.randrange(8)
            expected = sum(gcd(*(v for i, v in enumerate(a) if mask >> i & 1)) == target
                           for mask in range(1, 1 << len(a)))
            self.assertEqual(count_subsets_gcd_target(a, target), expected)
