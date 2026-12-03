import random
import unittest

from arrays.sort_by_frequency import sort_by_frequency


class TestSortByFrequency(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(sort_by_frequency([1, 1, 2, 2, 2, 3]), [3, 1, 1, 2, 2, 2])

    def test_edges(self):
        self.assertEqual(sort_by_frequency([]), [])
        self.assertEqual(sort_by_frequency([-2, -1, 0]), [0, -1, -2])

    def test_against_reference(self):
        rng = random.Random(402)
        for _ in range(120):
            a = [rng.randrange(-5, 6) for _ in range(rng.randrange(35))]
            self.assertEqual(sort_by_frequency(a), sorted(a, key=lambda v: (a.count(v), -v)))
