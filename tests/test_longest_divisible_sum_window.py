import random
import unittest

from arrays.longest_divisible_sum_window import longest_divisible_sum_window


class TestLongestDivisibleSumWindow(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(longest_divisible_sum_window([2, 7, 6, 1, 4, 5], 3), 4)

    def test_edges(self):
        self.assertEqual(longest_divisible_sum_window([], 1), 0)
        self.assertEqual(longest_divisible_sum_window([-2, 2], 5), 2)
        with self.assertRaises(ValueError): longest_divisible_sum_window([], 0)

    def test_against_reference(self):
        rng = random.Random(361)
        for _ in range(170):
            a = [rng.randrange(-10, 11) for _ in range(rng.randrange(25))]
            m = rng.randrange(1, 10)
            expected = max((j-i for i in range(len(a)) for j in range(i+1, len(a)+1) if sum(a[i:j]) % m == 0), default=0)
            self.assertEqual(longest_divisible_sum_window(a, m), expected)
