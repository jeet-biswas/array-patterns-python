import random
import unittest

from arrays.maximum_circular_minimum_distance import maximum_circular_minimum_distance


class TestMaximumCircularMinimumDistance(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(maximum_circular_minimum_distance([0, 3, 6, 9], 12, 3), 3)

    def test_edges(self):
        self.assertEqual(maximum_circular_minimum_distance([], 10, 0), 0)
        self.assertIsNone(maximum_circular_minimum_distance([], 10, 1))
        self.assertEqual(maximum_circular_minimum_distance([4], 10, 1), 10)
        for p, c, k in (([1, 1], 5, 1), ([5], 5, 1), ([], 0, 0), ([], 5, -1)):
            with self.assertRaises(ValueError): maximum_circular_minimum_distance(p, c, k)

    def test_against_reference(self):
        from itertools import combinations
        rng = random.Random(479)
        for _ in range(100):
            circumference = rng.randrange(1, 30)
            a = rng.sample(range(circumference), rng.randrange(min(circumference, 9)+1))
            k = rng.randrange(1, 7)
            scores = []
            for selected in combinations(sorted(a), k):
                gaps = [y-x for x, y in zip(selected, selected[1:])]+[selected[0]+circumference-selected[-1]]
                scores.append(min(gaps))
            self.assertEqual(maximum_circular_minimum_distance(a, circumference, k), max(scores, default=None))
