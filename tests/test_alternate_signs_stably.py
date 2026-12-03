import random
import unittest

from arrays.alternate_signs_stably import alternate_signs_stably


class TestAlternateSignsStably(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(alternate_signs_stably([1, 2, -3, -4, -5]), [1, -3, 2, -4, -5])

    def test_edges(self):
        self.assertEqual(alternate_signs_stably([]), [])
        self.assertEqual(alternate_signs_stably([0, -2, 3], False), [-2, 0, 3])
        self.assertEqual(alternate_signs_stably([-2, -1]), [-2, -1])

    def test_against_reference(self):
        rng = random.Random(398)
        for _ in range(100):
            a = [rng.randrange(-5, 6) for _ in range(rng.randrange(30))]
            flag = bool(rng.randrange(2))
            remaining = a[:]
            expected = []
            turn = flag
            while remaining:
                index = next((i for i, v in enumerate(remaining) if (v >= 0) == turn), None)
                if index is None:
                    expected.extend(remaining)
                    break
                expected.append(remaining.pop(index))
                turn = not turn
            self.assertEqual(alternate_signs_stably(a, flag), expected)
