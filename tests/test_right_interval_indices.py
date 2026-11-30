import random
import unittest

from arrays.right_interval_indices import right_interval_indices


class TestRightIntervalIndices(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(right_interval_indices([(3, 4), (2, 3), (1, 2)]), [None, 0, 1])

    def test_edges(self):
        self.assertEqual(right_interval_indices([]), [])
        self.assertEqual(right_interval_indices([(2, 2), (2, 3), (1, 2)]), [0, None, 0])
        with self.assertRaises(ValueError): right_interval_indices([(2, 1)])

    def test_against_reference(self):
        rng = random.Random(356)
        for _ in range(170):
            intervals = [tuple(sorted((rng.randrange(-20, 21), rng.randrange(-20, 21)))) for _ in range(rng.randrange(40))]
            expected = []
            for _, end in intervals:
                eligible = [(start, i) for i, (start, _) in enumerate(intervals) if start >= end]
                expected.append(min(eligible)[1] if eligible else None)
            self.assertEqual(right_interval_indices(intervals), expected)
