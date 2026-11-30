import random
import unittest

from arrays.minimum_xor_pairing_sum import minimum_xor_pairing_sum


class TestMinimumXorPairingSum(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_xor_pairing_sum([1, 2], [2, 3]), 2)

    def test_edges(self):
        self.assertEqual(minimum_xor_pairing_sum([], []), 0)
        with self.assertRaises(ValueError): minimum_xor_pairing_sum([1], [])
        with self.assertRaises(ValueError): minimum_xor_pairing_sum([-1], [0])

    def test_against_reference(self):
        from itertools import permutations
        rng = random.Random(344)
        for _ in range(90):
            n = rng.randrange(8)
            a = [rng.randrange(32) for _ in range(n)]
            b = [rng.randrange(32) for _ in range(n)]
            expected = min(sum(x ^ y for x, y in zip(a, order)) for order in permutations(b))
            self.assertEqual(minimum_xor_pairing_sum(a, b), expected)
