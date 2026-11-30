import random
import unittest

from arrays.longest_frequency_capped_window import longest_frequency_capped_window


class TestLongestFrequencyCappedWindow(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(longest_frequency_capped_window([1, 2, 3, 1, 2, 3, 1, 2], 2), 6)

    def test_edges(self):
        self.assertEqual(longest_frequency_capped_window([], 1), 0)
        self.assertEqual(longest_frequency_capped_window([1, 2], 0), 0)
        with self.assertRaises(ValueError): longest_frequency_capped_window([], -1)

    def test_against_reference(self):
        from collections import Counter
        rng = random.Random(331)
        for _ in range(150):
            a = [rng.randrange(5) for _ in range(rng.randrange(16))]
            k = rng.randrange(5)
            expected = max((j-i for i in range(len(a)) for j in range(i+1, len(a)+1) if max(Counter(a[i:j]).values()) <= k), default=0)
            self.assertEqual(longest_frequency_capped_window(a, k), expected)
