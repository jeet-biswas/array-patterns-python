import random
import unittest

from arrays.repeated_minimum_multiplication import repeated_minimum_multiplication


class TestRepeatedMinimumMultiplication(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(repeated_minimum_multiplication([2, 1, 3, 5, 6], 5, 2), [8, 4, 6, 5, 6])

    def test_edges(self):
        self.assertEqual(repeated_minimum_multiplication([], 0, 2), [])
        self.assertEqual(repeated_minimum_multiplication([2, 2], 1, 3), [6, 2])
        self.assertEqual(repeated_minimum_multiplication([2, 1], 5, 0), [2, 0])
        with self.assertRaises(ValueError): repeated_minimum_multiplication([], 1, 2)

    def test_against_reference(self):
        rng = random.Random(351)
        for _ in range(180):
            a = [rng.randrange(15) for _ in range(rng.randrange(1, 15))]
            k, multiplier = rng.randrange(30), rng.randrange(5)
            expected = a.copy()
            for _ in range(k):
                index = min(range(len(expected)), key=lambda i: (expected[i], i))
                expected[index] *= multiplier
            self.assertEqual(repeated_minimum_multiplication(a, k, multiplier), expected)
