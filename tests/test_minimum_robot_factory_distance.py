import random
import unittest

from arrays.minimum_robot_factory_distance import minimum_robot_factory_distance


class TestMinimumRobotFactoryDistance(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_robot_factory_distance([0, 4, 6], [(2, 2), (6, 2)]), 4)

    def test_edges(self):
        self.assertEqual(minimum_robot_factory_distance([], []), 0)
        self.assertIsNone(minimum_robot_factory_distance([1], []))
        with self.assertRaises(ValueError): minimum_robot_factory_distance([], [(0, -1)])

    def test_against_reference(self):
        from functools import lru_cache
        rng = random.Random(345)
        for _ in range(100):
            robots = [rng.randrange(-8, 9) for _ in range(rng.randrange(7))]
            factories = [(rng.randrange(-8, 9), rng.randrange(4)) for _ in range(rng.randrange(5))]
            @lru_cache(None)
            def assign(i, capacities):
                if i == len(robots): return 0
                best = float('inf')
                for j, remaining in enumerate(capacities):
                    if remaining:
                        after = list(capacities)
                        after[j] -= 1
                        best = min(best, abs(robots[i]-factories[j][0])+assign(i+1, tuple(after)))
                return best
            expected = assign(0, tuple(c for _, c in factories))
            self.assertEqual(minimum_robot_factory_distance(robots, factories), None if expected == float('inf') else expected)
