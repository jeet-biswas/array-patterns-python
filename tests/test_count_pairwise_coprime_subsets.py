import random
import unittest

from arrays.count_pairwise_coprime_subsets import count_pairwise_coprime_subsets


class TestCountPairwiseCoprimeSubsets(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(count_pairwise_coprime_subsets([2, 3, 4]), 6)

    def test_edges(self):
        self.assertEqual(count_pairwise_coprime_subsets([]), 1)
        self.assertEqual(count_pairwise_coprime_subsets([1, 1, 1]), 8)
        self.assertEqual(count_pairwise_coprime_subsets([0, 0]), 3)

    def test_against_reference(self):
        from math import gcd
        from itertools import combinations
        rng = random.Random(483)
        for _ in range(100):
            a = [rng.randrange(-8, 9) for _ in range(rng.randrange(10))]
            expected = 0
            for mask in range(1 << len(a)):
                b = [v for i, v in enumerate(a) if mask >> i & 1]
                expected += all(gcd(x, y) == 1 for x, y in combinations(b, 2))
            self.assertEqual(count_pairwise_coprime_subsets(a), expected)
