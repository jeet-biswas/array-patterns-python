import random
import unittest

from arrays.largest_binary_plus_order import largest_binary_plus_order


class TestLargestBinaryPlusOrder(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(largest_binary_plus_order([[0, 1, 0], [1, 1, 1], [0, 1, 0]]), 2)

    def test_edges(self):
        self.assertEqual(largest_binary_plus_order([]), 0)
        self.assertEqual(largest_binary_plus_order([[], []]), 0)
        self.assertEqual(largest_binary_plus_order([[1, 1, 1]]), 1)
        with self.assertRaises(ValueError): largest_binary_plus_order([[2]])
        with self.assertRaises(ValueError): largest_binary_plus_order([[1], []])

    def test_against_reference(self):
        rng = random.Random(386)
        for _ in range(120):
            r, c = rng.randrange(1, 7), rng.randrange(1, 7)
            g = [[rng.randrange(2) for _ in range(c)] for _ in range(r)]
            best = 0
            for i in range(r):
                for j in range(c):
                    for k in range(1, min(i+1, j+1, r-i, c-j)+1):
                        if all(g[i+d][j] and g[i-d][j] and g[i][j+d] and g[i][j-d] for d in range(k)):
                            best = max(best, k)
            self.assertEqual(largest_binary_plus_order(g), best)
