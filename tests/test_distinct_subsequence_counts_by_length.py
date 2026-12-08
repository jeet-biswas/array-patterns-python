import random
import unittest

from arrays.distinct_subsequence_counts_by_length import distinct_subsequence_counts_by_length


class TestDistinctSubsequenceCountsByLength(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(distinct_subsequence_counts_by_length([1, 2, 1]), [1, 2, 3, 1])

    def test_edges(self):
        self.assertEqual(distinct_subsequence_counts_by_length([]), [1])
        self.assertEqual(distinct_subsequence_counts_by_length([2, 2, 2]), [1, 1, 1, 1])

    def test_against_reference(self):
        rng = random.Random(473)
        for _ in range(100):
            a = [rng.randrange(-2, 3) for _ in range(rng.randrange(11))]
            sequences = {tuple(v for i, v in enumerate(a) if mask >> i & 1) for mask in range(1 << len(a))}
            self.assertEqual(distinct_subsequence_counts_by_length(a), [sum(len(b) == k for b in sequences) for k in range(len(a)+1)])
