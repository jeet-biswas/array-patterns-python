import random
import unittest

from arrays.maximum_subset_xor import maximum_subset_xor


class TestMaximumSubsetXor(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(maximum_subset_xor([2, 4, 5]), 7)

    def test_edges(self):
        self.assertEqual(maximum_subset_xor([]), 0)
        self.assertEqual(maximum_subset_xor([0, 0]), 0)
        self.assertEqual(maximum_subset_xor([1 << 100, 3]), (1 << 100)+3)
        with self.assertRaises(ValueError): maximum_subset_xor([-1])

    def test_against_reference(self):
        from functools import reduce
        from operator import xor
        rng = random.Random(450)
        for _ in range(100):
            a = [rng.randrange(128) for _ in range(rng.randrange(10))]
            expected = max(reduce(xor, (v for i, v in enumerate(a) if mask >> i & 1), 0) for mask in range(1 << len(a)))
            self.assertEqual(maximum_subset_xor(a), expected)
