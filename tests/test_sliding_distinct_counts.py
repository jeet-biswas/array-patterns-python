import random
import unittest

from arrays.sliding_distinct_counts import sliding_distinct_counts


class TestSlidingDistinctCounts(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(sliding_distinct_counts([1, 2, 1, 3, 4, 2, 3], 4), [3, 4, 4, 3])

    def test_edges(self):
        self.assertEqual(sliding_distinct_counts([], 2), [])
        self.assertEqual(sliding_distinct_counts([1, 1], 3), [])
        with self.assertRaises(ValueError): sliding_distinct_counts([], 0)

    def test_against_reference(self):
        rng = random.Random(329)
        for _ in range(170):
            a = [rng.randrange(-5, 6) for _ in range(rng.randrange(50))]
            width = rng.randrange(1, 55)
            self.assertEqual(sliding_distinct_counts(a, width), [len(set(a[i:i+width])) for i in range(len(a)-width+1)])
