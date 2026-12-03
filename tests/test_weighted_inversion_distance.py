import random
import unittest

from arrays.weighted_inversion_distance import weighted_inversion_distance


class TestWeightedInversionDistance(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(weighted_inversion_distance([4, 1, 3, 2]), 7)

    def test_edges(self):
        self.assertEqual(weighted_inversion_distance([]), 0)
        self.assertEqual(weighted_inversion_distance([2, 2, 2]), 0)
        self.assertEqual(weighted_inversion_distance([-1, -4]), 3)

    def test_against_reference(self):
        rng = random.Random(430)
        for _ in range(150):
            a = [rng.randrange(-20, 21) for _ in range(rng.randrange(35))]
            expected = sum(max(0, a[i]-a[j]) for i in range(len(a)) for j in range(i+1, len(a)))
            self.assertEqual(weighted_inversion_distance(a), expected)
