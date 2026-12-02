import random
import unittest

from arrays.second_greater_right import second_greater_right


class TestSecondGreaterRight(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(second_greater_right([2, 4, 0, 9, 6]), [9, 6, 6, None, None])

    def test_edges(self):
        self.assertEqual(second_greater_right([]), [])
        self.assertEqual(second_greater_right([2, 2, 3]), [None, None, None])

    def test_against_reference(self):
        rng = random.Random(372)
        for _ in range(180):
            a = [rng.randrange(-8, 9) for _ in range(rng.randrange(40))]
            expected = []
            for i, value in enumerate(a):
                greater = [x for x in a[i+1:] if x > value]
                expected.append(greater[1] if len(greater) > 1 else None)
            self.assertEqual(second_greater_right(a), expected)
