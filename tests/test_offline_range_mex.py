import random
import unittest

from arrays.offline_range_mex import offline_range_mex


class TestOfflineRangeMex(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(offline_range_mex([0, 1, 0, 3, 2], [(0, 5), (1, 4), (2, 2)]), [4, 2, 0])

    def test_edges(self):
        self.assertEqual(offline_range_mex([], [(0, 0)]), [0])
        self.assertEqual(offline_range_mex([-1, 100], [(0, 2)]), [0])
        for q in ([(-1, 0)], [(1, 0)], [(0, 2)]):
            with self.assertRaises(ValueError): offline_range_mex([0], q)

    def test_against_reference(self):
        rng = random.Random(448)
        for _ in range(120):
            a = [rng.randrange(-3, 12) for _ in range(rng.randrange(30))]
            queries = [tuple(sorted((rng.randrange(len(a)+1), rng.randrange(len(a)+1)))) for _ in range(20)]
            expected = []
            for l, r in queries:
                present = set(a[l:r])
                mex = 0
                while mex in present: mex += 1
                expected.append(mex)
            self.assertEqual(offline_range_mex(a, queries), expected)
