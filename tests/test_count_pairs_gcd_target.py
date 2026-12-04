import random
import unittest

from arrays.count_pairs_gcd_target import count_pairs_gcd_target


class TestCountPairsGcdTarget(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(count_pairs_gcd_target([2, 4, 6, 8], 2), 5)

    def test_edges(self):
        self.assertEqual(count_pairs_gcd_target([], 1), 0)
        self.assertEqual(count_pairs_gcd_target([3, 3, 3], 3), 3)
        with self.assertRaises(ValueError): count_pairs_gcd_target([0], 1)
        with self.assertRaises(ValueError): count_pairs_gcd_target([], 0)

    def test_against_reference(self):
        from math import gcd
        rng = random.Random(443)
        for _ in range(140):
            a = [rng.randrange(1, 80) for _ in range(rng.randrange(25))]
            target = rng.randrange(1, 12)
            expected = sum(gcd(a[i], a[j]) == target for i in range(len(a)) for j in range(i+1, len(a)))
            self.assertEqual(count_pairs_gcd_target(a, target), expected)
