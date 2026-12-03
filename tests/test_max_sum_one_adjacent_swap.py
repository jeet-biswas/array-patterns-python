import random
import unittest

from arrays.max_sum_one_adjacent_swap import max_sum_one_adjacent_swap


class TestMaxSumOneAdjacentSwap(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(max_sum_one_adjacent_swap([4, -9, 5, 6]), 15)

    def test_edges(self):
        self.assertIsNone(max_sum_one_adjacent_swap([]))
        self.assertEqual(max_sum_one_adjacent_swap([-3, -2]), -2)
        self.assertEqual(max_sum_one_adjacent_swap([5]), 5)

    def test_against_reference(self):
        rng = random.Random(432)
        for _ in range(120):
            a = [rng.randrange(-8, 9) for _ in range(rng.randrange(10))]
            candidates = [a[:]]
            for i in range(len(a)-1):
                b = a[:]
                b[i], b[i+1] = b[i+1], b[i]
                candidates.append(b)
            expected = max((sum(b[l:r]) for b in candidates for l in range(len(b)) for r in range(l+1, len(b)+1)), default=None)
            self.assertEqual(max_sum_one_adjacent_swap(a), expected)
