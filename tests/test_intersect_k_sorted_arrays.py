import random
import unittest

from arrays.intersect_k_sorted_arrays import intersect_k_sorted_arrays


class TestIntersectKSortedArrays(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(intersect_k_sorted_arrays([[1, 2, 2, 3], [2, 2, 3, 4], [0, 2, 3]]), [2, 3])

    def test_edges(self):
        self.assertEqual(intersect_k_sorted_arrays([]), [])
        self.assertEqual(intersect_k_sorted_arrays([[1], []]), [])
        self.assertEqual(intersect_k_sorted_arrays([[2, 2]]), [2])

    def test_against_reference(self):
        rng = random.Random(417)
        for _ in range(100):
            rows = [sorted(rng.randrange(-4, 5) for _ in range(rng.randrange(15))) for _ in range(rng.randrange(8))]
            expected = sorted(set.intersection(*(set(row) for row in rows))) if rows else []
            self.assertEqual(intersect_k_sorted_arrays(rows), expected)
