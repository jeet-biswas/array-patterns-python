import random
import unittest

from arrays.sum_pairwise_xors import sum_pairwise_xors


class TestSumPairwiseXors(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(sum_pairwise_xors([1, 2, 3]), 6)

    def test_edges(self):
        self.assertEqual(sum_pairwise_xors([]), 0)
        self.assertEqual(sum_pairwise_xors([5, 5]), 0)
        with self.assertRaises(ValueError): sum_pairwise_xors([-1])

    def test_against_reference(self):
        from itertools import combinations
        rng = random.Random(368)
        for _ in range(180):
            a = [rng.randrange(1024) for _ in range(rng.randrange(40))]
            self.assertEqual(sum_pairwise_xors(a), sum(x ^ y for x, y in combinations(a, 2)))
