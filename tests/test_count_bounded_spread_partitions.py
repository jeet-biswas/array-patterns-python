import random
import unittest

from arrays.count_bounded_spread_partitions import count_bounded_spread_partitions


class TestCountBoundedSpreadPartitions(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(count_bounded_spread_partitions([1, 2, 3], 1), 3)

    def test_edges(self):
        self.assertEqual(count_bounded_spread_partitions([], 0), 1)
        self.assertEqual(count_bounded_spread_partitions([4, 4, 4], 0), 4)
        with self.assertRaises(ValueError): count_bounded_spread_partitions([], -1)

    def test_against_reference(self):
        rng = random.Random(379)
        for _ in range(120):
            a = [rng.randrange(-5, 6) for _ in range(rng.randrange(1, 11))]
            limit = rng.randrange(6)
            expected = 0
            for mask in range(1 << (len(a)-1)):
                ends = [0]+[i+1 for i in range(len(a)-1) if mask >> i & 1]+[len(a)]
                expected += all(max(a[i:j])-min(a[i:j]) <= limit for i, j in zip(ends, ends[1:]))
            self.assertEqual(count_bounded_spread_partitions(a, limit), expected)
