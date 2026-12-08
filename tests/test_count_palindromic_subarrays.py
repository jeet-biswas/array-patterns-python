import random
import unittest

from arrays.count_palindromic_subarrays import count_palindromic_subarrays


class TestCountPalindromicSubarrays(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(count_palindromic_subarrays([1, 2, 1, 2]), 6)

    def test_edges(self):
        self.assertEqual(count_palindromic_subarrays([]), 0)
        self.assertEqual(count_palindromic_subarrays([3, 3, 3]), 6)

    def test_against_reference(self):
        rng = random.Random(466)
        for _ in range(160):
            a = [rng.randrange(-2, 3) for _ in range(rng.randrange(35))]
            self.assertEqual(count_palindromic_subarrays(a), sum(a[l:r] == a[l:r][::-1] for l in range(len(a)) for r in range(l+1, len(a)+1)))
