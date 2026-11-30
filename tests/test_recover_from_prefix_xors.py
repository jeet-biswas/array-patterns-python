import random
import unittest

from arrays.recover_from_prefix_xors import recover_from_prefix_xors


class TestRecoverFromPrefixXors(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(recover_from_prefix_xors([5, 2, 0, 3, 1]), [5, 7, 2, 3, 2])

    def test_edges(self):
        self.assertEqual(recover_from_prefix_xors([]), [])
        self.assertEqual(recover_from_prefix_xors([0, 0]), [0, 0])
        with self.assertRaises(ValueError): recover_from_prefix_xors([-1])

    def test_against_reference(self):
        from functools import reduce
        from operator import xor
        rng = random.Random(342)
        for _ in range(180):
            original = [rng.randrange(1024) for _ in range(rng.randrange(50))]
            prefixes = [reduce(xor, original[:i+1], 0) for i in range(len(original))]
            before = prefixes.copy()
            self.assertEqual(recover_from_prefix_xors(prefixes), original)
            self.assertEqual(prefixes, before)
