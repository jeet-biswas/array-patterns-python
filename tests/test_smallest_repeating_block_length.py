import random
import unittest

from arrays.smallest_repeating_block_length import smallest_repeating_block_length


class TestSmallestRepeatingBlockLength(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(smallest_repeating_block_length([1, 2, 1, 2, 1, 2]), 2)

    def test_edges(self):
        self.assertEqual(smallest_repeating_block_length([]), 0)
        self.assertEqual(smallest_repeating_block_length([1, 2, 1]), 3)
        self.assertEqual(smallest_repeating_block_length([4, 4, 4]), 1)

    def test_against_reference(self):
        rng = random.Random(464)
        for _ in range(150):
            a = [rng.randrange(3) for _ in range(rng.randrange(35))]
            expected = next((k for k in range(1, len(a)+1) if len(a) % k == 0 and a[:k]*(len(a)//k) == a), 0)
            self.assertEqual(smallest_repeating_block_length(a), expected)
