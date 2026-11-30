import random
import unittest

from arrays.count_target_sign_assignments import count_target_sign_assignments


class TestCountTargetSignAssignments(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(count_target_sign_assignments([1, 1, 1, 1, 1], 3), 5)

    def test_edges(self):
        self.assertEqual(count_target_sign_assignments([], 0), 1)
        self.assertEqual(count_target_sign_assignments([], 1), 0)
        self.assertEqual(count_target_sign_assignments([0, 0], 0), 4)

    def test_against_reference(self):
        from itertools import product
        rng = random.Random(347)
        for _ in range(140):
            a = [rng.randrange(-6, 7) for _ in range(rng.randrange(12))]
            target = rng.randrange(-20, 21)
            expected = sum(sum(x*s for x, s in zip(a, signs)) == target for signs in product((-1, 1), repeat=len(a)))
            self.assertEqual(count_target_sign_assignments(a, target), expected)
