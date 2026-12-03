import random
import unittest

from arrays.run_length_encode import run_length_encode


class TestRunLengthEncode(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(run_length_encode([1, 1, 2, 1, 1, 1]), [(1, 2), (2, 1), (1, 3)])

    def test_edges(self):
        self.assertEqual(run_length_encode([]), [])
        self.assertEqual(run_length_encode([-1, -1]), [(-1, 2)])

    def test_against_reference(self):
        from itertools import groupby
        rng = random.Random(405)
        for _ in range(120):
            a = [rng.randrange(4) for _ in range(rng.randrange(50))]
            expected = [(v, len(list(group))) for v, group in groupby(a)]
            self.assertEqual(run_length_encode(a), expected)
