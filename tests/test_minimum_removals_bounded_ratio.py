import random
import unittest

from arrays.minimum_removals_bounded_ratio import minimum_removals_bounded_ratio


class TestMinimumRemovalsBoundedRatio(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_removals_bounded_ratio([1, 2, 4, 8], 2), 2)

    def test_edges(self):
        self.assertEqual(minimum_removals_bounded_ratio([], 1), 0)
        self.assertEqual(minimum_removals_bounded_ratio([0, 0, 2], 3), 1)
        with self.assertRaises(ValueError): minimum_removals_bounded_ratio([1], 0)

    def test_against_reference(self):
        rng = random.Random(360)
        for _ in range(130):
            a = [rng.randrange(12) for _ in range(rng.randrange(11))]
            factor = rng.randrange(1, 5)
            kept = 0
            for mask in range(1, 1 << len(a)):
                s = [x for i, x in enumerate(a) if mask >> i & 1]
                if max(s) <= factor*min(s): kept = max(kept, len(s))
            self.assertEqual(minimum_removals_bounded_ratio(a, factor), len(a)-kept)
