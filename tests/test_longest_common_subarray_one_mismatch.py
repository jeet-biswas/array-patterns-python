import random
import unittest

from arrays.longest_common_subarray_one_mismatch import longest_common_subarray_one_mismatch


class TestLongestCommonSubarrayOneMismatch(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(longest_common_subarray_one_mismatch([1, 2, 3, 4], [1, 9, 3, 4]), 4)

    def test_edges(self):
        self.assertEqual(longest_common_subarray_one_mismatch([], [1]), 0)
        self.assertEqual(longest_common_subarray_one_mismatch([1], [9]), 1)
        self.assertEqual(longest_common_subarray_one_mismatch([1, 2], [3, 4]), 1)

    def test_against_reference(self):
        rng = random.Random(486)
        for _ in range(120):
            a, b = [[rng.randrange(4) for _ in range(rng.randrange(12))] for _ in range(2)]
            expected = max((length for i in range(len(a)) for j in range(len(b))
                            for length in range(1, min(len(a)-i, len(b)-j)+1)
                            if sum(a[i+k] != b[j+k] for k in range(length)) <= 1), default=0)
            self.assertEqual(longest_common_subarray_one_mismatch(a, b), expected)
