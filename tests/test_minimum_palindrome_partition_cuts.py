import random
import unittest

from arrays.minimum_palindrome_partition_cuts import minimum_palindrome_partition_cuts


class TestMinimumPalindromePartitionCuts(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_palindrome_partition_cuts([1, 2, 1, 3, 3]), 1)

    def test_edges(self):
        self.assertEqual(minimum_palindrome_partition_cuts([]), 0)
        self.assertEqual(minimum_palindrome_partition_cuts([1, 2, 3]), 2)
        self.assertEqual(minimum_palindrome_partition_cuts([2, 2]), 0)

    def test_against_reference(self):
        rng = random.Random(467)
        for _ in range(100):
            a = [rng.randrange(3) for _ in range(rng.randrange(1, 10))]
            best = len(a)-1
            for mask in range(1 << (len(a)-1)):
                cuts = [0]+[i for i in range(1, len(a)) if mask >> (i-1) & 1]+[len(a)]
                if all(a[l:r] == a[l:r][::-1] for l, r in zip(cuts, cuts[1:])): best = min(best, len(cuts)-2)
            self.assertEqual(minimum_palindrome_partition_cuts(a), best)
