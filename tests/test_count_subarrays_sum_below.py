import random
import unittest

from arrays.count_subarrays_sum_below import count_subarrays_sum_below


class TestCountSubarraysSumBelow(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(count_subarrays_sum_below([2, -1, 3], 3), 4)

    def test_edges(self):
        self.assertEqual(count_subarrays_sum_below([], 0), 0)
        self.assertEqual(count_subarrays_sum_below([0, 0], 0), 0)
        self.assertEqual(count_subarrays_sum_below([-2, -1], 0), 3)

    def test_against_reference(self):
        rng = random.Random(437)
        for _ in range(140):
            a = [rng.randrange(-8, 9) for _ in range(rng.randrange(25))]
            t = rng.randrange(-15, 16)
            expected = sum(sum(a[l:r]) < t for l in range(len(a)) for r in range(l+1, len(a)+1))
            self.assertEqual(count_subarrays_sum_below(a, t), expected)
