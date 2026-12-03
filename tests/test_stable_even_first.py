import random
import unittest

from arrays.stable_even_first import stable_even_first


class TestStableEvenFirst(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(stable_even_first([3, 2, 4, 1]), [2, 4, 3, 1])

    def test_edges(self):
        self.assertEqual(stable_even_first([]), [])
        self.assertEqual(stable_even_first([-3, 0, -2, -1]), [0, -2, -3, -1])

    def test_against_reference(self):
        rng = random.Random(397)
        for _ in range(100):
            a = [rng.randrange(-20, 21) for _ in range(rng.randrange(40))]
            before = a[:]
            self.assertEqual(stable_even_first(a), sorted(a, key=lambda v: v % 2))
            self.assertEqual(a, before)
