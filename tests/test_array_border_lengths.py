import random
import unittest

from arrays.array_border_lengths import array_border_lengths


class TestArrayBorderLengths(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(array_border_lengths([1, 2, 1, 2, 1]), [1, 3])

    def test_edges(self):
        self.assertEqual(array_border_lengths([]), [])
        self.assertEqual(array_border_lengths([1]), [])
        self.assertEqual(array_border_lengths([2, 2, 2, 2]), [1, 2, 3])

    def test_against_reference(self):
        rng = random.Random(463)
        for _ in range(150):
            a = [rng.randrange(3) for _ in range(rng.randrange(40))]
            self.assertEqual(array_border_lengths(a), [k for k in range(1, len(a)) if a[:k] == a[-k:]])
