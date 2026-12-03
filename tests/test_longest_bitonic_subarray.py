import random
import unittest

from arrays.longest_bitonic_subarray import longest_bitonic_subarray


class TestLongestBitonicSubarray(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(longest_bitonic_subarray([1, 3, 5, 4, 2, 6]), 5)

    def test_edges(self):
        self.assertEqual(longest_bitonic_subarray([]), 0)
        self.assertEqual(longest_bitonic_subarray([2, 2, 2]), 1)
        self.assertEqual(longest_bitonic_subarray([3, 2, 1]), 3)

    def test_against_reference(self):
        rng = random.Random(418)
        for _ in range(100):
            a = [rng.randrange(-4, 5) for _ in range(rng.randrange(12))]
            best = 0
            for l in range(len(a)):
                for r in range(l+1, len(a)+1):
                    if any(all(a[i] < a[i+1] for i in range(l, p)) and all(a[i] > a[i+1] for i in range(p, r-1))
                           for p in range(l, r)): best = max(best, r-l)
            self.assertEqual(longest_bitonic_subarray(a), best)
