import random
import unittest

from arrays.minimum_stones_after_halving import minimum_stones_after_halving


class TestMinimumStonesAfterHalving(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_stones_after_halving([5, 4, 9], 2), 12)

    def test_edges(self):
        self.assertEqual(minimum_stones_after_halving([], 0), 0)
        self.assertEqual(minimum_stones_after_halving([0, 1], 100), 1)
        with self.assertRaises(ValueError): minimum_stones_after_halving([], 1)
        with self.assertRaises(ValueError): minimum_stones_after_halving([-1], 0)

    def test_against_reference(self):
        from functools import lru_cache
        @lru_cache(None)
        def reference(state, rounds):
            if rounds == 0: return sum(state)
            return min(reference(tuple(sorted(state[:i]+((x+1)//2,)+state[i+1:])), rounds-1) for i, x in enumerate(state))
        rng = random.Random(352)
        for _ in range(100):
            a = [rng.randrange(20) for _ in range(rng.randrange(1, 6))]
            k = rng.randrange(7)
            self.assertEqual(minimum_stones_after_halving(a, k), reference(tuple(sorted(a)), k))
