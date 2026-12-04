import random
import unittest

from arrays.shortest_target_sum_window import shortest_target_sum_window


class TestShortestTargetSumWindow(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(shortest_target_sum_window([1, 2, -2, 3, 3], 3), (3, 4))

    def test_edges(self):
        self.assertIsNone(shortest_target_sum_window([], 0))
        self.assertIsNone(shortest_target_sum_window([1, 2], 8))
        self.assertEqual(shortest_target_sum_window([0, 0], 0), (0, 1))

    def test_against_reference(self):
        rng = random.Random(438)
        for _ in range(140):
            a = [rng.randrange(-5, 6) for _ in range(rng.randrange(25))]
            target = rng.randrange(-10, 11)
            windows = [(r-l, l, r) for l in range(len(a)) for r in range(l+1, len(a)+1) if sum(a[l:r]) == target]
            expected = min(windows)[1:] if windows else None
            self.assertEqual(shortest_target_sum_window(a, target), expected)
