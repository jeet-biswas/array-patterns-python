import random
import unittest

from arrays.minimum_monotone_binary_flips import minimum_monotone_binary_flips


class TestMinimumMonotoneBinaryFlips(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_monotone_binary_flips([0, 0, 1, 1, 0]), 1)

    def test_edges(self):
        self.assertEqual(minimum_monotone_binary_flips([]), 0)
        self.assertEqual(minimum_monotone_binary_flips([1, 1, 0, 0]), 2)
        with self.assertRaises(ValueError): minimum_monotone_binary_flips([2])

    def test_against_reference(self):
        rng = random.Random(422)
        for _ in range(150):
            a = [rng.randrange(2) for _ in range(rng.randrange(40))]
            expected = min(sum(a[:split])+sum(1-v for v in a[split:]) for split in range(len(a)+1))
            self.assertEqual(minimum_monotone_binary_flips(a), expected)
