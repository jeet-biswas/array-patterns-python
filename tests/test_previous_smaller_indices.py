import random
import unittest

from arrays.previous_smaller_indices import previous_smaller_indices


class TestPreviousSmallerIndices(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(previous_smaller_indices([4, 5, 2, 10, 8]), [None, 0, None, 2, 2])

    def test_edges(self):
        self.assertEqual(previous_smaller_indices([]), [])
        self.assertEqual(previous_smaller_indices([2, 2]), [None, None])

    def test_against_reference(self):
        rng = random.Random(373)
        for _ in range(180):
            a = [rng.randrange(-10, 11) for _ in range(rng.randrange(40))]
            expected = [max((j for j in range(i) if a[j] < value), default=None) for i, value in enumerate(a)]
            self.assertEqual(previous_smaller_indices(a), expected)
