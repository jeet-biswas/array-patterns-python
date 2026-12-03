import random
import unittest

from arrays.merge_k_sorted_arrays import merge_k_sorted_arrays


class TestMergeKSortedArrays(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(merge_k_sorted_arrays([[1, 4], [1, 3, 5], [], [2]]), [1, 1, 2, 3, 4, 5])

    def test_edges(self):
        self.assertEqual(merge_k_sorted_arrays([]), [])
        self.assertEqual(merge_k_sorted_arrays([[], []]), [])

    def test_against_reference(self):
        rng = random.Random(416)
        for _ in range(100):
            rows = [sorted(rng.randrange(-10, 11) for _ in range(rng.randrange(15))) for _ in range(rng.randrange(12))]
            before = [r[:] for r in rows]
            self.assertEqual(merge_k_sorted_arrays(rows), sorted(v for row in rows for v in row))
            self.assertEqual(rows, before)
