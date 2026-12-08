import random
import unittest

from arrays.minimum_window_hitting_cost import minimum_window_hitting_cost


class TestMinimumWindowHittingCost(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_window_hitting_cost([5, 1, 4, 2, 6], 3), 3)

    def test_edges(self):
        self.assertEqual(minimum_window_hitting_cost([], 1), 0)
        self.assertEqual(minimum_window_hitting_cost([2, 3], 1), 5)
        self.assertEqual(minimum_window_hitting_cost([2, 3], 3), 0)
        with self.assertRaises(ValueError): minimum_window_hitting_cost([], 0)
        with self.assertRaises(ValueError): minimum_window_hitting_cost([-1], 2)

    def test_against_reference(self):
        rng = random.Random(484)
        for _ in range(100):
            a = [rng.randrange(8) for _ in range(rng.randrange(10))]
            width = rng.randrange(1, 12)
            expected = min(sum(v for i, v in enumerate(a) if mask >> i & 1) for mask in range(1 << len(a))
                           if all(any(mask >> i & 1 for i in range(l, l+width)) for l in range(len(a)-width+1)))
            self.assertEqual(minimum_window_hitting_cost(a, width), expected)
