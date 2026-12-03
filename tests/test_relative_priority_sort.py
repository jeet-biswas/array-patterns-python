import random
import unittest

from arrays.relative_priority_sort import relative_priority_sort


class TestRelativePrioritySort(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(relative_priority_sort([2, 3, 1, 3, 2, 4], [3, 1]), [3, 3, 1, 2, 2, 4])

    def test_edges(self):
        self.assertEqual(relative_priority_sort([], [1]), [])
        self.assertEqual(relative_priority_sort([2, -1, 2], [2, 2]), [2, 2, -1])

    def test_against_reference(self):
        rng = random.Random(401)
        for _ in range(120):
            a = [rng.randrange(-5, 6) for _ in range(rng.randrange(25))]
            p = [rng.randrange(-5, 6) for _ in range(rng.randrange(12))]
            remaining, expected = a[:], []
            for v in p:
                expected.extend([v]*remaining.count(v))
                remaining = [x for x in remaining if x != v]
            expected.extend(sorted(remaining))
            self.assertEqual(relative_priority_sort(a, p), expected)
