import random
import unittest

from arrays.longest_alternating_parity_subarray import longest_alternating_parity_subarray


class TestLongestAlternatingParitySubarray(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(longest_alternating_parity_subarray([2, 3, 4, 7, 9, 2]), 4)

    def test_edges(self):
        self.assertEqual(longest_alternating_parity_subarray([]), 0)
        self.assertEqual(longest_alternating_parity_subarray([-3, -2, -1, 0]), 4)
        self.assertEqual(longest_alternating_parity_subarray([2, 4]), 1)

    def test_against_reference(self):
        rng = random.Random(419)
        for _ in range(120):
            a = [rng.randrange(-8, 9) for _ in range(rng.randrange(20))]
            expected = max((r-l for l in range(len(a)) for r in range(l+1, len(a)+1)
                            if all((a[i]-a[i-1]) % 2 for i in range(l+1, r))), default=0)
            self.assertEqual(longest_alternating_parity_subarray(a), expected)
