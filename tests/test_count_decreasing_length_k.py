import random
import unittest

from arrays.count_decreasing_length_k import count_decreasing_length_k


class TestCountDecreasingLengthK(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(count_decreasing_length_k([5, 4, 3, 2], 3), 4)

    def test_edges(self):
        self.assertEqual(count_decreasing_length_k([], 0), 1)
        self.assertEqual(count_decreasing_length_k([2, 2], 2), 0)
        self.assertEqual(count_decreasing_length_k([1], 2), 0)
        with self.assertRaises(ValueError): count_decreasing_length_k([], -1)

    def test_against_reference(self):
        from itertools import combinations
        rng = random.Random(427)
        for _ in range(120):
            a = [rng.randrange(-4, 5) for _ in range(rng.randrange(11))]
            k = rng.randrange(6)
            expected = sum(all(b[i] > b[i+1] for i in range(len(b)-1)) for b in combinations(a, k))
            self.assertEqual(count_decreasing_length_k(a, k), expected)
