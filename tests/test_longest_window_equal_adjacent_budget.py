import random
import unittest

from arrays.longest_window_equal_adjacent_budget import longest_window_equal_adjacent_budget


class TestLongestWindowEqualAdjacentBudget(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(longest_window_equal_adjacent_budget([1, 1, 2, 2, 3], 1), 4)

    def test_edges(self):
        self.assertEqual(longest_window_equal_adjacent_budget([], 0), 0)
        self.assertEqual(longest_window_equal_adjacent_budget([2, 2, 2], 0), 1)
        self.assertEqual(longest_window_equal_adjacent_budget([1, 2, 1], 0), 3)
        with self.assertRaises(ValueError): longest_window_equal_adjacent_budget([], -1)

    def test_against_reference(self):
        rng = random.Random(456)
        for _ in range(140):
            a = [rng.randrange(-3, 4) for _ in range(rng.randrange(25))]
            budget = rng.randrange(5)
            expected = max((r-l for l in range(len(a)) for r in range(l+1, len(a)+1)
                            if sum(a[i] == a[i-1] for i in range(l+1, r)) <= budget), default=0)
            self.assertEqual(longest_window_equal_adjacent_budget(a, budget), expected)
