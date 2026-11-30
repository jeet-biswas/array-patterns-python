import random
import unittest

from arrays.count_sum_equals_length_subarrays import count_sum_equals_length_subarrays


class TestCountSumEqualsLengthSubarrays(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(count_sum_equals_length_subarrays([1, 2, 0]), 3)

    def test_edges(self):
        self.assertEqual(count_sum_equals_length_subarrays([]), 0)
        self.assertEqual(count_sum_equals_length_subarrays([1, 1, 1]), 6)

    def test_against_reference(self):
        rng = random.Random(333)
        for _ in range(180):
            a = [rng.randrange(-3, 5) for _ in range(rng.randrange(25))]
            expected = sum(sum(a[i:j]) == j-i for i in range(len(a)) for j in range(i+1, len(a)+1))
            self.assertEqual(count_sum_equals_length_subarrays(a), expected)
