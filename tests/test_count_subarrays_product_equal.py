import random
import unittest

from arrays.count_subarrays_product_equal import count_subarrays_product_equal


class TestCountSubarraysProductEqual(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(count_subarrays_product_equal([2, -1, -1, 2], 2), 4)

    def test_edges(self):
        self.assertEqual(count_subarrays_product_equal([], 1), 0)
        self.assertEqual(count_subarrays_product_equal([0, 1, 0], 0), 5)
        self.assertEqual(count_subarrays_product_equal([10**20, 10**20], 10**40), 1)

    def test_against_reference(self):
        from math import prod
        rng = random.Random(440)
        for _ in range(140):
            a = [rng.randrange(-3, 4) for _ in range(rng.randrange(16))]
            target = rng.randrange(-15, 16)
            self.assertEqual(count_subarrays_product_equal(a, target),
                             sum(prod(a[l:r]) == target for l in range(len(a)) for r in range(l+1, len(a)+1)))
