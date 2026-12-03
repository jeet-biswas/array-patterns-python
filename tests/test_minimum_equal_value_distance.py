import random
import unittest

from arrays.minimum_equal_value_distance import minimum_equal_value_distance


class TestMinimumEqualValueDistance(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_equal_value_distance([1, 2, 3, 1, 2, 2]), 1)

    def test_edges(self):
        self.assertIsNone(minimum_equal_value_distance([]))
        self.assertIsNone(minimum_equal_value_distance([1, 2]))
        self.assertEqual(minimum_equal_value_distance([-1, 0, -1]), 2)

    def test_against_reference(self):
        rng = random.Random(403)
        for _ in range(120):
            a = [rng.randrange(-5, 6) for _ in range(rng.randrange(30))]
            expected = min((j-i for i in range(len(a)) for j in range(i+1, len(a)) if a[i] == a[j]), default=None)
            self.assertEqual(minimum_equal_value_distance(a), expected)
