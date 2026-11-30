import random
import unittest

from arrays.minimum_adjacent_color_removal_cost import minimum_adjacent_color_removal_cost


class TestMinimumAdjacentColorRemovalCost(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_adjacent_color_removal_cost([1, 1, 2, 2, 2, 1], [3, 5, 2, 7, 1, 4]), 6)

    def test_edges(self):
        self.assertEqual(minimum_adjacent_color_removal_cost([], []), 0)
        with self.assertRaises(ValueError): minimum_adjacent_color_removal_cost([1], [])
        with self.assertRaises(ValueError): minimum_adjacent_color_removal_cost([1], [-1])

    def test_against_reference(self):
        rng = random.Random(341)
        for _ in range(130):
            n = rng.randrange(11)
            colors = [rng.randrange(4) for _ in range(n)]
            costs = [rng.randrange(10) for _ in range(n)]
            expected = sum(costs)
            for mask in range(1 << n):
                remaining = [x for i, x in enumerate(colors) if mask >> i & 1]
                if all(x != y for x, y in zip(remaining, remaining[1:])):
                    expected = min(expected, sum(cost for i, cost in enumerate(costs) if not mask >> i & 1))
            self.assertEqual(minimum_adjacent_color_removal_cost(colors, costs), expected)
