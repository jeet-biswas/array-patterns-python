import random
import unittest

from arrays.shortest_common_supersequence import shortest_common_supersequence


class TestShortestCommonSupersequence(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(shortest_common_supersequence([1, 2], [2, 3]), [1, 2, 3])

    def test_edges(self):
        self.assertEqual(shortest_common_supersequence([], []), [])
        self.assertEqual(shortest_common_supersequence([], [-1, 2]), [-1, 2])
        self.assertEqual(shortest_common_supersequence([1], [2]), [1, 2])

    def test_against_reference(self):
        rng = random.Random(469)
        def subsequences(a):
            return {tuple(v for i, v in enumerate(a) if mask >> i & 1) for mask in range(1 << len(a))}
        def contains(big, small):
            cursor = 0
            for value in big:
                if cursor < len(small) and value == small[cursor]: cursor += 1
            return cursor == len(small)
        for _ in range(100):
            a, b = [[rng.randrange(3) for _ in range(rng.randrange(7))] for _ in range(2)]
            result = shortest_common_supersequence(a, b)
            common = max(map(len, subsequences(a) & subsequences(b)))
            self.assertEqual(len(result), len(a)+len(b)-common)
            self.assertTrue(contains(result, a) and contains(result, b))
