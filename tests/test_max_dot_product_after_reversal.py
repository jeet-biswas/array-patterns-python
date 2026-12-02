import random
import unittest

from arrays.max_dot_product_after_reversal import max_dot_product_after_reversal


class TestMaxDotProductAfterReversal(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(max_dot_product_after_reversal([1, 2, 3], [3, 2, 1]), 14)

    def test_edges(self):
        self.assertEqual(max_dot_product_after_reversal([], []), 0)
        self.assertEqual(max_dot_product_after_reversal([-2], [3]), -6)
        with self.assertRaises(ValueError): max_dot_product_after_reversal([1], [])

    def test_against_reference(self):
        rng = random.Random(358)
        for _ in range(150):
            n = rng.randrange(12)
            a = [rng.randrange(-8, 9) for _ in range(n)]
            b = [rng.randrange(-8, 9) for _ in range(n)]
            expected = max(sum(x*y for x, y in zip(a[:i]+a[i:j][::-1]+a[j:], b)) for i in range(n+1) for j in range(i, n+1))
            self.assertEqual(max_dot_product_after_reversal(a, b), expected)
