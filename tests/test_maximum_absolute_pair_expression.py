import random
import unittest

from arrays.maximum_absolute_pair_expression import maximum_absolute_pair_expression


class TestMaximumAbsolutePairExpression(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(maximum_absolute_pair_expression([1, 2, 3, 4], [-1, 4, 5, 6]), 13)

    def test_edges(self):
        self.assertEqual(maximum_absolute_pair_expression([], []), 0)
        self.assertEqual(maximum_absolute_pair_expression([3], [-4]), 0)
        with self.assertRaises(ValueError): maximum_absolute_pair_expression([1], [])

    def test_against_reference(self):
        rng = random.Random(337)
        for _ in range(170):
            n = rng.randrange(30)
            a = [rng.randrange(-20, 21) for _ in range(n)]
            b = [rng.randrange(-20, 21) for _ in range(n)]
            expected = max((abs(a[i]-a[j])+abs(b[i]-b[j])+abs(i-j) for i in range(n) for j in range(n)), default=0)
            self.assertEqual(maximum_absolute_pair_expression(a, b), expected)
