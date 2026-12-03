import random
import unittest

from arrays.total_subarray_distinct_counts import total_subarray_distinct_counts


class TestTotalSubarrayDistinctCounts(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(total_subarray_distinct_counts([1, 2, 1]), 9)

    def test_edges(self):
        self.assertEqual(total_subarray_distinct_counts([]), 0)
        self.assertEqual(total_subarray_distinct_counts([2, 2, 2]), 6)

    def test_against_reference(self):
        rng = random.Random(434)
        for _ in range(120):
            a = [rng.randrange(-5, 6) for _ in range(rng.randrange(25))]
            expected = sum(len(set(a[l:r])) for l in range(len(a)) for r in range(l+1, len(a)+1))
            self.assertEqual(total_subarray_distinct_counts(a), expected)
