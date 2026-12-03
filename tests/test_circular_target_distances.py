import random
import unittest

from arrays.circular_target_distances import circular_target_distances


class TestCircularTargetDistances(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(circular_target_distances([1, 0, 0, 0, 0], 1), [0, 1, 2, 2, 1])

    def test_edges(self):
        self.assertEqual(circular_target_distances([], 0), [])
        self.assertEqual(circular_target_distances([1, 2], 3), [None, None])
        self.assertEqual(circular_target_distances([0], 0), [0])

    def test_against_reference(self):
        rng = random.Random(411)
        for _ in range(120):
            a = [rng.randrange(4) for _ in range(rng.randrange(35))]
            t = rng.randrange(5)
            expected = [min((min(abs(i-j), len(a)-abs(i-j)) for j, v in enumerate(a) if v == t), default=None)
                        for i in range(len(a))]
            self.assertEqual(circular_target_distances(a, t), expected)
