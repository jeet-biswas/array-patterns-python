import random
import unittest

from arrays.compose_index_permutations import compose_index_permutations


class TestComposeIndexPermutations(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(compose_index_permutations([2, 0, 1], [1, 0, 2]), [2, 1, 0])

    def test_edges(self):
        self.assertEqual(compose_index_permutations([], []), [])
        for a, b in (([0], []), ([0, 0], [0, 1]), ([-1], [0])):
            with self.assertRaises(ValueError): compose_index_permutations(a, b)

    def test_against_reference(self):
        rng = random.Random(407)
        for n in range(30):
            a, b = list(range(n)), list(range(n))
            rng.shuffle(a)
            rng.shuffle(b)
            first_stage, final = [None]*n, [None]*n
            for i in range(n): first_stage[a[i]] = i
            for i in range(n): final[b[i]] = first_stage[i]
            expected = [final.index(i) for i in range(n)]
            self.assertEqual(compose_index_permutations(a, b), expected)
