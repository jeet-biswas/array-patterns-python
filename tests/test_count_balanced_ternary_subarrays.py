import random
import unittest

from arrays.count_balanced_ternary_subarrays import count_balanced_ternary_subarrays


class TestCountBalancedTernarySubarrays(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(count_balanced_ternary_subarrays([0, 1, 2, 0, 1, 2]), 5)

    def test_edges(self):
        self.assertEqual(count_balanced_ternary_subarrays([]), 0)
        self.assertEqual(count_balanced_ternary_subarrays([0, 0]), 0)
        with self.assertRaises(ValueError): count_balanced_ternary_subarrays([-1])

    def test_against_reference(self):
        rng = random.Random(421)
        for _ in range(120):
            a = [rng.randrange(3) for _ in range(rng.randrange(25))]
            expected = sum(a[l:r].count(0) == a[l:r].count(1) == a[l:r].count(2)
                           for l in range(len(a)) for r in range(l+1, len(a)+1))
            self.assertEqual(count_balanced_ternary_subarrays(a), expected)
