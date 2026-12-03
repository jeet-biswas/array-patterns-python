import random
import unittest

from arrays.adjacent_swaps_between_permutations import adjacent_swaps_between_permutations


class TestAdjacentSwapsBetweenPermutations(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(adjacent_swaps_between_permutations([3, 1, 2], [1, 2, 3]), 2)

    def test_edges(self):
        self.assertEqual(adjacent_swaps_between_permutations([], []), 0)
        for a, b in (([1, 1], [1, 1]), ([1], [2]), ([1], [])):
            with self.assertRaises(ValueError): adjacent_swaps_between_permutations(a, b)

    def test_against_reference(self):
        rng = random.Random(409)
        for _ in range(120):
            a = rng.sample(range(-30, 31), rng.randrange(20))
            b = a[:]
            rng.shuffle(b)
            working, swaps = a[:], 0
            for i, value in enumerate(b):
                j = working.index(value)
                while j > i:
                    working[j], working[j-1] = working[j-1], working[j]
                    swaps += 1
                    j -= 1
            self.assertEqual(adjacent_swaps_between_permutations(a, b), swaps)
