import random
import unittest

from arrays.largest_one_bordered_square import largest_one_bordered_square


class TestLargestOneBorderedSquare(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(largest_one_bordered_square([[1, 1, 1], [1, 0, 1], [1, 1, 1]]), 9)

    def test_edges(self):
        self.assertEqual(largest_one_bordered_square([]), 0)
        self.assertEqual(largest_one_bordered_square([[], []]), 0)
        self.assertEqual(largest_one_bordered_square([[0]]), 0)
        self.assertEqual(largest_one_bordered_square([[1, 1]]), 1)
        with self.assertRaises(ValueError): largest_one_bordered_square([[1], []])
        with self.assertRaises(ValueError): largest_one_bordered_square([[-1]])

    def test_against_reference(self):
        rng = random.Random(387)
        for _ in range(120):
            r, c = rng.randrange(1, 7), rng.randrange(1, 7)
            g = [[rng.randrange(2) for _ in range(c)] for _ in range(r)]
            best = 0
            for i in range(r):
                for j in range(c):
                    for s in range(1, min(r-i, c-j)+1):
                        if all(g[x][y] for x in range(i, i+s) for y in range(j, j+s)
                               if x in (i, i+s-1) or y in (j, j+s-1)):
                            best = max(best, s*s)
            self.assertEqual(largest_one_bordered_square(g), best)
