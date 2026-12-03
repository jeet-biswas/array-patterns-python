import random
import unittest

from arrays.count_bitonic_subsequences import count_bitonic_subsequences


class TestCountBitonicSubsequences(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(count_bitonic_subsequences([1, 3, 2, 1]), 4)

    def test_edges(self):
        self.assertEqual(count_bitonic_subsequences([]), 0)
        self.assertEqual(count_bitonic_subsequences([2, 2, 2]), 0)
        self.assertEqual(count_bitonic_subsequences([-2, -1, -2]), 1)

    def test_against_reference(self):
        rng = random.Random(425)
        for _ in range(100):
            a = [rng.randrange(-3, 4) for _ in range(rng.randrange(10))]
            count = 0
            for mask in range(1 << len(a)):
                b = [v for i, v in enumerate(a) if mask >> i & 1]
                count += any(all(b[i] < b[i+1] for i in range(p)) and all(b[i] > b[i+1] for i in range(p, len(b)-1))
                             for p in range(1, len(b)-1))
            self.assertEqual(count_bitonic_subsequences(a), count)
