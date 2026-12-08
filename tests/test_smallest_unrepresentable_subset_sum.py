import random
import unittest

from arrays.smallest_unrepresentable_subset_sum import smallest_unrepresentable_subset_sum


class TestSmallestUnrepresentableSubsetSum(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(smallest_unrepresentable_subset_sum([1, 2, 2, 7]), 6)

    def test_edges(self):
        self.assertEqual(smallest_unrepresentable_subset_sum([]), 1)
        self.assertEqual(smallest_unrepresentable_subset_sum([2, 3]), 1)
        with self.assertRaises(ValueError): smallest_unrepresentable_subset_sum([0])

    def test_against_reference(self):
        rng = random.Random(480)
        for _ in range(100):
            a = [rng.randrange(1, 12) for _ in range(rng.randrange(11))]
            sums = {sum(v for i, v in enumerate(a) if mask >> i & 1) for mask in range(1 << len(a))}
            expected = next(v for v in range(1, sum(a)+2) if v not in sums)
            self.assertEqual(smallest_unrepresentable_subset_sum(a), expected)
