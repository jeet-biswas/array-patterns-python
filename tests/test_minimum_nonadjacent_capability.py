import random
import unittest

from arrays.minimum_nonadjacent_capability import minimum_nonadjacent_capability


class TestMinimumNonadjacentCapability(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_nonadjacent_capability([2, 3, 5, 9], 2), 5)

    def test_edges(self):
        self.assertEqual(minimum_nonadjacent_capability([], 0), 0)
        self.assertIsNone(minimum_nonadjacent_capability([], 1))
        self.assertEqual(minimum_nonadjacent_capability([-4, -1, -3], 2), -3)
        with self.assertRaises(ValueError): minimum_nonadjacent_capability([], -1)

    def test_against_reference(self):
        from itertools import combinations
        rng = random.Random(478)
        for _ in range(130):
            a = [rng.randrange(-8, 9) for _ in range(rng.randrange(14))]
            k = rng.randrange(1, 6)
            expected = min((max(a[i] for i in indices) for indices in combinations(range(len(a)), k)
                            if all(y-x > 1 for x, y in zip(indices, indices[1:]))), default=None)
            self.assertEqual(minimum_nonadjacent_capability(a, k), expected)
