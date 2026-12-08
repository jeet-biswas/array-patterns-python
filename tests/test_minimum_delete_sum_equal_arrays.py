import random
import unittest

from arrays.minimum_delete_sum_equal_arrays import minimum_delete_sum_equal_arrays


class TestMinimumDeleteSumEqualArrays(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_delete_sum_equal_arrays([1, 5, 2], [5, 3]), 6)

    def test_edges(self):
        self.assertEqual(minimum_delete_sum_equal_arrays([], [1, 2]), 3)
        self.assertEqual(minimum_delete_sum_equal_arrays([0, 0], [0]), 0)
        with self.assertRaises(ValueError): minimum_delete_sum_equal_arrays([-1], [])

    def test_against_reference(self):
        rng = random.Random(471)
        def subs(a):
            return {tuple(v for i, v in enumerate(a) if mask >> i & 1) for mask in range(1 << len(a))}
        for _ in range(100):
            a, b = [[rng.randrange(6) for _ in range(rng.randrange(8))] for _ in range(2)]
            expected = sum(a)+sum(b)-2*max(map(sum, subs(a) & subs(b)))
            self.assertEqual(minimum_delete_sum_equal_arrays(a, b), expected)
