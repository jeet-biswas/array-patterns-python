import random
import unittest

from arrays.max_unique_row_selection_sum import max_unique_row_selection_sum


class TestMaxUniqueRowSelectionSum(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(max_unique_row_selection_sum([[1, 2, 3], [4, 3, 2], [1, 1, 1]]), 8)

    def test_edges(self):
        self.assertEqual(max_unique_row_selection_sum([]), 0)
        self.assertEqual(max_unique_row_selection_sum([[], [0], []]), 0)
        self.assertEqual(max_unique_row_selection_sum([[5, 5], [5]]), 5)
        with self.assertRaises(ValueError): max_unique_row_selection_sum([[-1]])

    def test_against_reference(self):
        rng = random.Random(383)
        for _ in range(100):
            rows = [[rng.randrange(7) for _ in range(rng.randrange(4))] for _ in range(rng.randrange(6))]
            before = [row[:] for row in rows]
            def solve(i, used):
                if i == len(rows): return 0
                return max([solve(i+1, used)]+[v+solve(i+1, used | {v}) for v in rows[i] if v not in used])
            self.assertEqual(max_unique_row_selection_sum(rows), solve(0, set()))
            self.assertEqual(rows, before)
