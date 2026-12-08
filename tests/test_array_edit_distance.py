import random
import unittest

from arrays.array_edit_distance import array_edit_distance


class TestArrayEditDistance(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(array_edit_distance([1, 2, 3], [1, 4, 3, 5]), 2)

    def test_edges(self):
        self.assertEqual(array_edit_distance([], [1, 2]), 2)
        self.assertEqual(array_edit_distance([], []), 0)
        self.assertEqual(array_edit_distance([-1, 2], [-1, 2]), 0)

    def test_against_reference(self):
        from functools import lru_cache
        rng = random.Random(470)
        for _ in range(100):
            a, b = [[rng.randrange(3) for _ in range(rng.randrange(8))] for _ in range(2)]
            @lru_cache(None)
            def reference(i, j):
                if i == len(a): return len(b)-j
                if j == len(b): return len(a)-i
                return min(1+reference(i+1, j), 1+reference(i, j+1), (a[i] != b[j])+reference(i+1, j+1))
            self.assertEqual(array_edit_distance(a, b), reference(0, 0))
