import random
import unittest

from arrays.max_sum_exact_k_nonadjacent import max_sum_exact_k_nonadjacent


class TestMaxSumExactKNonadjacent(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(max_sum_exact_k_nonadjacent([5, 9, 4, 2, 7], 3), 16)

    def test_edges(self):
        self.assertEqual(max_sum_exact_k_nonadjacent([], 0), 0)
        self.assertIsNone(max_sum_exact_k_nonadjacent([1, 2], 2))
        self.assertEqual(max_sum_exact_k_nonadjacent([-5, -2, -3], 2), -8)
        with self.assertRaises(ValueError): max_sum_exact_k_nonadjacent([], -1)

    def test_against_reference(self):
        from itertools import combinations
        rng = random.Random(477)
        for _ in range(130):
            a = [rng.randrange(-8, 9) for _ in range(rng.randrange(14))]
            k = rng.randrange(6)
            expected = max((sum(a[i] for i in indices) for indices in combinations(range(len(a)), k)
                            if all(y-x > 1 for x, y in zip(indices, indices[1:]))), default=None)
            self.assertEqual(max_sum_exact_k_nonadjacent(a, k), expected)
