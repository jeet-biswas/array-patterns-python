import random
import unittest

from arrays.count_visible_height_pairs import count_visible_height_pairs


class TestCountVisibleHeightPairs(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(count_visible_height_pairs([5, 3, 3, 5]), 6)

    def test_edges(self):
        self.assertEqual(count_visible_height_pairs([]), 0)
        self.assertEqual(count_visible_height_pairs([2, 2, 2]), 3)
        self.assertEqual(count_visible_height_pairs([1, 3, 1]), 2)

    def test_against_reference(self):
        rng = random.Random(374)
        for _ in range(180):
            a = [rng.randrange(-5, 6) for _ in range(rng.randrange(25))]
            expected = sum(all(x <= min(a[i], a[j]) for x in a[i+1:j]) for i in range(len(a)) for j in range(i+1, len(a)))
            self.assertEqual(count_visible_height_pairs(a), expected)
