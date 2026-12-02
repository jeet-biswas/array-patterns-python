import random
import unittest

from arrays.longest_bounded_step_subsequence import longest_bounded_step_subsequence


class TestLongestBoundedStepSubsequence(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(longest_bounded_step_subsequence([1, 5, 2, 3, 7, 4], 1), 4)

    def test_edges(self):
        self.assertEqual(longest_bounded_step_subsequence([], 0), 0)
        self.assertEqual(longest_bounded_step_subsequence([2, 1, 2], 0), 2)
        with self.assertRaises(ValueError): longest_bounded_step_subsequence([], -1)

    def test_against_reference(self):
        rng = random.Random(377)
        for _ in range(120):
            a = [rng.randrange(-6, 7) for _ in range(rng.randrange(11))]
            limit = rng.randrange(6)
            expected = 0
            for mask in range(1 << len(a)):
                s = [x for i, x in enumerate(a) if mask >> i & 1]
                if all(abs(x-y) <= limit for x, y in zip(s, s[1:])): expected = max(expected, len(s))
            self.assertEqual(longest_bounded_step_subsequence(a, limit), expected)
