import random
import unittest

from arrays.closed_interval_coverage_counts import closed_interval_coverage_counts


class TestClosedIntervalCoverageCounts(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(closed_interval_coverage_counts([(1, 3), (3, 5), (3, 3)], [0, 1, 3, 5, 6]), [0, 1, 3, 1, 0])

    def test_edges(self):
        self.assertEqual(closed_interval_coverage_counts([], [1, 2]), [0, 0])
        with self.assertRaises(ValueError): closed_interval_coverage_counts([(2, 1)], [])

    def test_against_reference(self):
        rng = random.Random(354)
        for _ in range(170):
            intervals = [tuple(sorted((rng.randrange(-20, 21), rng.randrange(-20, 21)))) for _ in range(rng.randrange(40))]
            queries = [rng.randrange(-25, 26) for _ in range(30)]
            expected = [sum(left <= x <= right for left, right in intervals) for x in queries]
            self.assertEqual(closed_interval_coverage_counts(intervals, queries), expected)
