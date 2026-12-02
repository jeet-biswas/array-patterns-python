import random
import unittest

from arrays.count_increasing_subsequences import count_increasing_subsequences


class TestCountIncreasingSubsequences(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(count_increasing_subsequences([1, 2, 3]), 7)

    def test_edges(self):
        self.assertEqual(count_increasing_subsequences([]), 0)
        self.assertEqual(count_increasing_subsequences([2, 2, 2]), 3)

    def test_against_reference(self):
        rng = random.Random(375)
        for _ in range(140):
            a = [rng.randrange(-5, 6) for _ in range(rng.randrange(12))]
            expected = 0
            for mask in range(1, 1 << len(a)):
                s = [x for i, x in enumerate(a) if mask >> i & 1]
                expected += all(x < y for x, y in zip(s, s[1:]))
            self.assertEqual(count_increasing_subsequences(a), expected)
