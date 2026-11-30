import random
import unittest

from arrays.count_duplicate_free_subarrays import count_duplicate_free_subarrays


class TestCountDuplicateFreeSubarrays(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(count_duplicate_free_subarrays([1, 2, 1]), 5)

    def test_edges(self):
        self.assertEqual(count_duplicate_free_subarrays([]), 0)
        self.assertEqual(count_duplicate_free_subarrays([3, 3, 3]), 3)

    def test_against_reference(self):
        rng = random.Random(332)
        for _ in range(180):
            a = [rng.randrange(-5, 6) for _ in range(rng.randrange(25))]
            expected = sum(len(set(a[i:j])) == j-i for i in range(len(a)) for j in range(i+1, len(a)+1))
            self.assertEqual(count_duplicate_free_subarrays(a), expected)
