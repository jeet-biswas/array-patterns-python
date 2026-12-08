import random
import unittest

from arrays.count_subsequence_embeddings import count_subsequence_embeddings


class TestCountSubsequenceEmbeddings(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(count_subsequence_embeddings([1, 2, 1, 2, 1], [1, 2, 1]), 4)

    def test_edges(self):
        self.assertEqual(count_subsequence_embeddings([], []), 1)
        self.assertEqual(count_subsequence_embeddings([], [1]), 0)
        self.assertEqual(count_subsequence_embeddings([1, 1, 1], [1, 1]), 3)

    def test_against_reference(self):
        from itertools import combinations
        rng = random.Random(472)
        for _ in range(120):
            a = [rng.randrange(3) for _ in range(rng.randrange(12))]
            p = [rng.randrange(3) for _ in range(rng.randrange(6))]
            self.assertEqual(count_subsequence_embeddings(a, p), sum(list(b) == p for b in combinations(a, len(p))))
