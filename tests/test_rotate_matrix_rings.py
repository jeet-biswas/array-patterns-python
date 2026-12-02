import random
import unittest

from arrays.rotate_matrix_rings import rotate_matrix_rings


class TestRotateMatrixRings(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(rotate_matrix_rings([[1, 2], [3, 4]], 1), [[3, 1], [4, 2]])

    def test_edges(self):
        self.assertEqual(rotate_matrix_rings([], 5), [])
        self.assertEqual(rotate_matrix_rings([[], []], 1), [[], []])
        self.assertEqual(rotate_matrix_rings([[1, 2, 3]], -1), [[2, 3, 1]])
        self.assertEqual(rotate_matrix_rings([[1], [2], [3]], 1), [[3], [1], [2]])
        with self.assertRaises(ValueError): rotate_matrix_rings([[1], []], 0)

    def test_against_reference(self):
        from collections import defaultdict
        rng = random.Random(389)
        for _ in range(150):
            r, c = rng.randrange(1, 7), rng.randrange(1, 7)
            g = [[i*c+j for j in range(c)] for i in range(r)]
            before = [row[:] for row in g]
            groups = defaultdict(list)
            seen = set()
            i = j = direction = 0
            directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
            for _ in range(r*c):
                groups[min(i, j, r-1-i, c-1-j)].append((i, j))
                seen.add((i, j))
                di, dj = directions[direction]
                ni, nj = i+di, j+dj
                if not (0 <= ni < r and 0 <= nj < c) or (ni, nj) in seen:
                    direction = (direction+1) % 4
                    di, dj = directions[direction]
                i, j = i+di, j+dj
            shift = rng.randrange(-20, 21)
            expected = [row[:] for row in g]
            for ring in groups.values():
                vals = [g[x][y] for x, y in ring]
                for _ in range(shift % len(vals)): vals = vals[-1:]+vals[:-1]
                for (i, j), value in zip(ring, vals): expected[i][j] = value
            self.assertEqual(rotate_matrix_rings(g, shift), expected)
            self.assertEqual(g, before)
            self.assertEqual(rotate_matrix_rings(rotate_matrix_rings(g, shift), -shift), g)
