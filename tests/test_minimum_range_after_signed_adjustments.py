import random
import unittest

from arrays.minimum_range_after_signed_adjustments import minimum_range_after_signed_adjustments


class TestMinimumRangeAfterSignedAdjustments(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_range_after_signed_adjustments([1, 3, 6], 3), 3)

    def test_edges(self):
        self.assertEqual(minimum_range_after_signed_adjustments([], 2), 0)
        self.assertEqual(minimum_range_after_signed_adjustments([-3, 7], 0), 10)
        with self.assertRaises(ValueError): minimum_range_after_signed_adjustments([], -1)

    def test_against_reference(self):
        rng = random.Random(340)
        for _ in range(140):
            a = [rng.randrange(-10, 11) for _ in range(rng.randrange(1, 11))]
            k = rng.randrange(8)
            expected = min(max(s)-min(s) for mask in range(1 << len(a)) for s in [[x+k if mask >> i & 1 else x-k for i, x in enumerate(a)]])
            self.assertEqual(minimum_range_after_signed_adjustments(a, k), expected)
