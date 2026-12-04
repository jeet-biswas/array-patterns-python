import random
import unittest

from arrays.count_pairs_sum_divisible import count_pairs_sum_divisible


class TestCountPairsSumDivisible(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(count_pairs_sum_divisible([1, 2, 3, 4, 5, 6], 3), 5)

    def test_edges(self):
        self.assertEqual(count_pairs_sum_divisible([], 2), 0)
        self.assertEqual(count_pairs_sum_divisible([0, 0, 0], 1), 3)
        with self.assertRaises(ValueError): count_pairs_sum_divisible([], 0)

    def test_against_reference(self):
        rng = random.Random(447)
        for _ in range(140):
            a = [rng.randrange(-20, 21) for _ in range(rng.randrange(30))]
            m = rng.randrange(1, 15)
            expected = sum((a[i]+a[j]) % m == 0 for i in range(len(a)) for j in range(i+1, len(a)))
            self.assertEqual(count_pairs_sum_divisible(a, m), expected)
