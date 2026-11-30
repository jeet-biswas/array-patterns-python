import random
import unittest

from arrays.sliding_kth_smallest import sliding_kth_smallest


class TestSlidingKthSmallest(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(sliding_kth_smallest([4, 1, 3, 2, 5], 3, 2), [3, 2, 3])

    def test_edges(self):
        self.assertEqual(sliding_kth_smallest([], 1, 1), [])
        self.assertEqual(sliding_kth_smallest([2, 2, 2], 2, 1), [2, 2])
        with self.assertRaises(ValueError): sliding_kth_smallest([1], 2, 3)

    def test_against_reference(self):
        rng = random.Random(330)
        for _ in range(160):
            a = [rng.randrange(-10, 11) for _ in range(rng.randrange(50))]
            width = rng.randrange(1, 55)
            rank = rng.randrange(1, width+1)
            expected = [sorted(a[i:i+width])[rank-1] for i in range(len(a)-width+1)]
            self.assertEqual(sliding_kth_smallest(a, width, rank), expected)
