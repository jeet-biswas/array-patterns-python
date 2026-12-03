import random
import unittest

from arrays.multiset_symmetric_difference import multiset_symmetric_difference


class TestMultisetSymmetricDifference(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(multiset_symmetric_difference([1, 1, 2], [1, 3, 3]), [1, 2, 3, 3])

    def test_edges(self):
        self.assertEqual(multiset_symmetric_difference([], []), [])
        self.assertEqual(multiset_symmetric_difference([-1, -1], [-1, -1]), [])

    def test_against_reference(self):
        rng = random.Random(400)
        for _ in range(120):
            a, b = [[rng.randrange(-4, 5) for _ in range(rng.randrange(25))] for _ in range(2)]
            remaining = b[:]
            unmatched = []
            for v in a:
                if v in remaining: remaining.remove(v)
                else: unmatched.append(v)
            self.assertEqual(multiset_symmetric_difference(a, b), sorted(unmatched+remaining))
