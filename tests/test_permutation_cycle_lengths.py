import random
import unittest

from arrays.permutation_cycle_lengths import permutation_cycle_lengths


class TestPermutationCycleLengths(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(permutation_cycle_lengths([1, 0, 3, 4, 2, 5]), [2, 2, 3, 3, 3, 1])

    def test_edges(self):
        self.assertEqual(permutation_cycle_lengths([]), [])
        self.assertEqual(permutation_cycle_lengths([0]), [1])
        with self.assertRaises(ValueError): permutation_cycle_lengths([1, 1])

    def test_against_reference(self):
        rng = random.Random(408)
        for n in range(35):
            p = list(range(n))
            rng.shuffle(p)
            expected = []
            for i in range(n):
                seen = set()
                while i not in seen:
                    seen.add(i)
                    i = p[i]
                expected.append(len(seen))
            self.assertEqual(permutation_cycle_lengths(p), expected)
