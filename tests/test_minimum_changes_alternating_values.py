import random
import unittest

from arrays.minimum_changes_alternating_values import minimum_changes_alternating_values


class TestMinimumChangesAlternatingValues(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_changes_alternating_values([3, 1, 3, 2, 4, 3]), 3)

    def test_edges(self):
        self.assertEqual(minimum_changes_alternating_values([]), 0)
        self.assertEqual(minimum_changes_alternating_values([7]), 0)
        self.assertEqual(minimum_changes_alternating_values([2, 2, 2, 2]), 2)
        self.assertEqual(minimum_changes_alternating_values([-1, 0, -1, 0]), 0)

    def test_against_reference(self):
        rng = random.Random(457)
        for _ in range(140):
            a = [rng.randrange(-3, 4) for _ in range(rng.randrange(25))]
            candidates = set(a) | {10, 11}
            expected = min(sum(v != (x if i % 2 == 0 else y) for i, v in enumerate(a))
                           for x in candidates for y in candidates if x != y)
            self.assertEqual(minimum_changes_alternating_values(a), expected)
