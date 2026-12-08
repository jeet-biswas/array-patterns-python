import random
import unittest

from arrays.longest_repeated_nonoverlapping_subarray import longest_repeated_nonoverlapping_subarray


class TestLongestRepeatedNonoverlappingSubarray(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(longest_repeated_nonoverlapping_subarray([1, 2, 1, 2, 1]), 2)

    def test_edges(self):
        self.assertEqual(longest_repeated_nonoverlapping_subarray([]), 0)
        self.assertEqual(longest_repeated_nonoverlapping_subarray([1, 2, 3]), 0)
        self.assertEqual(longest_repeated_nonoverlapping_subarray([4]*7), 3)

    def test_against_reference(self):
        rng = random.Random(474)
        for _ in range(120):
            a = [rng.randrange(4) for _ in range(rng.randrange(18))]
            expected = max((length for length in range(1, len(a)//2+1)
                            for i in range(len(a)-length+1) for j in range(i+length, len(a)-length+1)
                            if a[i:i+length] == a[j:j+length]), default=0)
            self.assertEqual(longest_repeated_nonoverlapping_subarray(a), expected)
