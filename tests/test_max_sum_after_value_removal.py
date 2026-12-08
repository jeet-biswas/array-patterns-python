import random
import unittest

from arrays.max_sum_after_value_removal import max_sum_after_value_removal


class TestMaxSumAfterValueRemoval(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(max_sum_after_value_removal([1, -2, 3, -2, 4]), 8)

    def test_edges(self):
        self.assertIsNone(max_sum_after_value_removal([]))
        self.assertEqual(max_sum_after_value_removal([-5, -2]), -2)
        self.assertEqual(max_sum_after_value_removal([3, 3]), 6)

    def test_against_reference(self):
        rng = random.Random(485)
        for _ in range(120):
            a = [rng.randrange(-5, 6) for _ in range(rng.randrange(12))]
            candidates = [a]+[[v for v in a if v != removed] for removed in set(a)]
            expected = max((sum(b[l:r]) for b in candidates for l in range(len(b)) for r in range(l+1, len(b)+1)), default=None)
            self.assertEqual(max_sum_after_value_removal(a), expected)
