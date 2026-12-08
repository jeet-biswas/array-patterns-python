import random
import unittest

from arrays.longest_palindromic_subarray import longest_palindromic_subarray


class TestLongestPalindromicSubarray(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(longest_palindromic_subarray([9, 1, 2, 2, 1, 8]), (1, 5))

    def test_edges(self):
        self.assertEqual(longest_palindromic_subarray([]), (0, 0))
        self.assertEqual(longest_palindromic_subarray([1, 2, 3]), (0, 1))

    def test_against_reference(self):
        rng = random.Random(465)
        for _ in range(130):
            a = [rng.randrange(-2, 3) for _ in range(rng.randrange(25))]
            candidates = [(-(r-l), l, r) for l in range(len(a)) for r in range(l+1, len(a)+1) if a[l:r] == a[l:r][::-1]]
            expected = min(candidates)[1:] if candidates else (0, 0)
            self.assertEqual(longest_palindromic_subarray(a), expected)
