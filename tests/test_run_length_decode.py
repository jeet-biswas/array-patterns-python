import random
import unittest

from arrays.run_length_decode import run_length_decode


class TestRunLengthDecode(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(run_length_decode([(2, 3), (-1, 2)]), [2, 2, 2, -1, -1])

    def test_edges(self):
        self.assertEqual(run_length_decode([]), [])
        for count in (0, -1, 1.5, True):
            with self.assertRaises(ValueError): run_length_decode([(1, count)])

    def test_against_reference(self):
        rng = random.Random(406)
        for _ in range(120):
            runs = [(rng.randrange(-3, 4), rng.randrange(1, 7)) for _ in range(rng.randrange(12))]
            expected = []
            for value, count in runs:
                for _ in range(count): expected.append(value)
            self.assertEqual(run_length_decode(runs), expected)
