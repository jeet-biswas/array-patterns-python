import random
import unittest

from arrays.find_subarray_occurrences import find_subarray_occurrences


class TestFindSubarrayOccurrences(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(find_subarray_occurrences([1, 2, 1, 2, 1], [1, 2, 1]), [0, 2])

    def test_edges(self):
        self.assertEqual(find_subarray_occurrences([], []), [0])
        self.assertEqual(find_subarray_occurrences([1, 2], []), [0, 1, 2])
        self.assertEqual(find_subarray_occurrences([], [1]), [])

    def test_against_reference(self):
        rng = random.Random(462)
        for _ in range(150):
            a = [rng.randrange(-2, 3) for _ in range(rng.randrange(35))]
            p = [rng.randrange(-2, 3) for _ in range(rng.randrange(8))]
            self.assertEqual(find_subarray_occurrences(a, p), [i for i in range(len(a)-len(p)+1) if a[i:i+len(p)] == p])
