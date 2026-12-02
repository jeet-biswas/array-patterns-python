import random
import unittest

from arrays.longest_convex_subsequence import longest_convex_subsequence


class TestLongestConvexSubsequence(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(longest_convex_subsequence([1, 2, 4, 7]), 4)

    def test_edges(self):
        self.assertEqual(longest_convex_subsequence([]), 0)
        self.assertEqual(longest_convex_subsequence([3, 3, 3]), 2)

    def test_against_reference(self):
        rng = random.Random(376)
        for _ in range(120):
            a = [rng.randrange(-8, 9) for _ in range(rng.randrange(11))]
            expected = 0
            for mask in range(1 << len(a)):
                s = [x for i, x in enumerate(a) if mask >> i & 1]
                differences = [y-x for x, y in zip(s, s[1:])]
                if all(x < y for x, y in zip(differences, differences[1:])): expected = max(expected, len(s))
            self.assertEqual(longest_convex_subsequence(a), expected)
