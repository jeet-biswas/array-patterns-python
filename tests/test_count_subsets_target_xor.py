import random
import unittest

from arrays.count_subsets_target_xor import count_subsets_target_xor


class TestCountSubsetsTargetXor(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(count_subsets_target_xor([1, 2, 3], 0), 2)

    def test_edges(self):
        self.assertEqual(count_subsets_target_xor([], 0), 1)
        self.assertEqual(count_subsets_target_xor([0, 0], 0), 4)
        self.assertEqual(count_subsets_target_xor([], 1), 0)
        with self.assertRaises(ValueError): count_subsets_target_xor([-1], 0)

    def test_against_reference(self):
        from functools import reduce
        from operator import xor
        rng = random.Random(343)
        for _ in range(140):
            a = [rng.randrange(32) for _ in range(rng.randrange(12))]
            target = rng.randrange(64)
            expected = sum(reduce(xor, (x for i, x in enumerate(a) if mask >> i & 1), 0) == target for mask in range(1 << len(a)))
            self.assertEqual(count_subsets_target_xor(a, target), expected)
