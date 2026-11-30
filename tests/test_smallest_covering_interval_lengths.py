import random
import unittest

from arrays.smallest_covering_interval_lengths import smallest_covering_interval_lengths


class TestSmallestCoveringIntervalLengths(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(smallest_covering_interval_lengths([(1, 4), (2, 4), (3, 6), (4, 4)], [2, 3, 4, 5]), [3, 3, 1, 4])

    def test_edges(self):
        self.assertEqual(smallest_covering_interval_lengths([], [1]), [None])
        self.assertEqual(smallest_covering_interval_lengths([(1, 1)], [1, 1]), [1, 1])
        with self.assertRaises(ValueError): smallest_covering_interval_lengths([(2, 1)], [])

    def test_against_reference(self):
        rng = random.Random(355)
        for _ in range(170):
            intervals = [tuple(sorted((rng.randrange(-20, 21), rng.randrange(-20, 21)))) for _ in range(rng.randrange(40))]
            queries = [rng.randrange(-25, 26) for _ in range(30)]
            expected = [min((right-left+1 for left, right in intervals if left <= x <= right), default=None) for x in queries]
            self.assertEqual(smallest_covering_interval_lengths(intervals, queries), expected)
