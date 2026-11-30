import random
import unittest

from arrays.maximum_score_repeated_thirds import maximum_score_repeated_thirds


class TestMaximumScoreRepeatedThirds(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(maximum_score_repeated_thirds([10, 10, 10], 3), 30)
        self.assertEqual(maximum_score_repeated_thirds([1, 10, 3, 3, 3], 3), 17)

    def test_edges(self):
        self.assertEqual(maximum_score_repeated_thirds([], 0), 0)
        self.assertEqual(maximum_score_repeated_thirds([0], 4), 0)
        with self.assertRaises(ValueError): maximum_score_repeated_thirds([], 1)
        with self.assertRaises(ValueError): maximum_score_repeated_thirds([-1], 0)

    def test_against_reference(self):
        from functools import lru_cache
        @lru_cache(None)
        def reference(state, rounds):
            if rounds == 0: return 0
            return max(x+reference(tuple(sorted(state[:i]+((x+2)//3,)+state[i+1:])), rounds-1) for i, x in enumerate(state))
        rng = random.Random(350)
        for _ in range(100):
            a = [rng.randrange(20) for _ in range(rng.randrange(1, 6))]
            k = rng.randrange(6)
            self.assertEqual(maximum_score_repeated_thirds(a, k), reference(tuple(sorted(a)), k))
