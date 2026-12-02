import random
import unittest

from arrays.max_adjacent_distance_after_reversal import max_adjacent_distance_after_reversal


class TestMaxAdjacentDistanceAfterReversal(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(max_adjacent_distance_after_reversal([2, 3, 1, 5, 4]), 10)

    def test_edges(self):
        self.assertEqual(max_adjacent_distance_after_reversal([]), 0)
        self.assertEqual(max_adjacent_distance_after_reversal([1, 7]), 6)

    def test_against_reference(self):
        rng = random.Random(359)
        for _ in range(170):
            a = [rng.randrange(-10, 11) for _ in range(rng.randrange(13))]
            def score(s): return sum(abs(x-y) for x, y in zip(s, s[1:]))
            expected = max(score(a[:i]+a[i:j][::-1]+a[j:]) for i in range(len(a)+1) for j in range(i, len(a)+1))
            self.assertEqual(max_adjacent_distance_after_reversal(a), expected)
