import random
import unittest

from arrays.count_subarrays_exact_range import count_subarrays_exact_range


class TestCountSubarraysExactRange(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(count_subarrays_exact_range([1, 2, 3], 1), 2)

    def test_edges(self):
        self.assertEqual(count_subarrays_exact_range([], 0), 0)
        self.assertEqual(count_subarrays_exact_range([2, 2, 2], 0), 6)
        with self.assertRaises(ValueError): count_subarrays_exact_range([], -1)

    def test_against_reference(self):
        rng = random.Random(433)
        for _ in range(120):
            a = [rng.randrange(-5, 6) for _ in range(rng.randrange(25))]
            d = rng.randrange(12)
            expected = sum(max(a[l:r])-min(a[l:r]) == d for l in range(len(a)) for r in range(l+1, len(a)+1))
            self.assertEqual(count_subarrays_exact_range(a, d), expected)
