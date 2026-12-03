import random
import unittest

from arrays.longest_balanced_ternary import longest_balanced_ternary


class TestLongestBalancedTernary(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(longest_balanced_ternary([0, 1, 2, 0, 1, 2, 1]), 6)

    def test_edges(self):
        self.assertEqual(longest_balanced_ternary([]), 0)
        self.assertEqual(longest_balanced_ternary([0, 1, 1]), 0)
        with self.assertRaises(ValueError): longest_balanced_ternary([3])

    def test_against_reference(self):
        rng = random.Random(420)
        for _ in range(120):
            a = [rng.randrange(3) for _ in range(rng.randrange(25))]
            expected = max((r-l for l in range(len(a)) for r in range(l+1, len(a)+1)
                            if a[l:r].count(0) == a[l:r].count(1) == a[l:r].count(2)), default=0)
            self.assertEqual(longest_balanced_ternary(a), expected)
