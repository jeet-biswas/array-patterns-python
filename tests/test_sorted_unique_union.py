import random
import unittest

from arrays.sorted_unique_union import sorted_unique_union


class TestSortedUniqueUnion(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(sorted_unique_union([1, 1, 3], [2, 3, 4]), [1, 2, 3, 4])

    def test_edges(self):
        self.assertEqual(sorted_unique_union([], []), [])
        self.assertEqual(sorted_unique_union([], [-2, -2, 0]), [-2, 0])

    def test_against_reference(self):
        rng = random.Random(399)
        for _ in range(120):
            a, b = [sorted(rng.randrange(-9, 10) for _ in range(rng.randrange(30))) for _ in range(2)]
            self.assertEqual(sorted_unique_union(a, b), sorted(set(a+b)))
