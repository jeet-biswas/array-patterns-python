import random
import unittest

from arrays.count_monotone_sum_decompositions import count_monotone_sum_decompositions


class TestCountMonotoneSumDecompositions(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(count_monotone_sum_decompositions([2, 3, 2]), 4)

    def test_edges(self):
        self.assertEqual(count_monotone_sum_decompositions([]), 1)
        self.assertEqual(count_monotone_sum_decompositions([0, 0]), 1)
        with self.assertRaises(ValueError): count_monotone_sum_decompositions([-1])

    def test_against_reference(self):
        from itertools import product
        rng = random.Random(378)
        for _ in range(100):
            a = [rng.randrange(5) for _ in range(rng.randrange(6))]
            expected = 0
            for first in product(*(range(x+1) for x in a)):
                second = [x-y for x, y in zip(a, first)]
                expected += all(x <= y for x, y in zip(first, first[1:])) and all(x >= y for x, y in zip(second, second[1:]))
            self.assertEqual(count_monotone_sum_decompositions(a), expected)
