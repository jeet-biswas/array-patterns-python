import random
import unittest

from arrays.minimum_nondecreasing_deletions import minimum_nondecreasing_deletions


class TestMinimumNondecreasingDeletions(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_nondecreasing_deletions([3, 1, 2, 2, 0]), 2)

    def test_edges(self):
        self.assertEqual(minimum_nondecreasing_deletions([]), 0)
        self.assertEqual(minimum_nondecreasing_deletions([2, 2, 2]), 0)
        self.assertEqual(minimum_nondecreasing_deletions([3, 2, 1]), 2)

    def test_against_reference(self):
        rng = random.Random(423)
        for _ in range(100):
            a = [rng.randrange(-4, 5) for _ in range(rng.randrange(10))]
            best = 0
            for mask in range(1 << len(a)):
                b = [v for i, v in enumerate(a) if mask >> i & 1]
                if all(b[i] <= b[i+1] for i in range(len(b)-1)): best = max(best, len(b))
            self.assertEqual(minimum_nondecreasing_deletions(a), len(a)-best)
