import random
import unittest

from arrays.longest_palindromic_subsequence_length import longest_palindromic_subsequence_length


class TestLongestPalindromicSubsequenceLength(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(longest_palindromic_subsequence_length([1, 2, 3, 2, 4, 1]), 5)

    def test_edges(self):
        self.assertEqual(longest_palindromic_subsequence_length([]), 0)
        self.assertEqual(longest_palindromic_subsequence_length([1, 1, 1]), 3)

    def test_against_reference(self):
        rng = random.Random(468)
        for _ in range(100):
            a = [rng.randrange(-2, 3) for _ in range(rng.randrange(11))]
            best = 0
            for mask in range(1 << len(a)):
                b = [v for i, v in enumerate(a) if mask >> i & 1]
                if b == b[::-1]: best = max(best, len(b))
            self.assertEqual(longest_palindromic_subsequence_length(a), best)
