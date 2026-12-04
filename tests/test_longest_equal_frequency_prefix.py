import random
import unittest

from arrays.longest_equal_frequency_prefix import longest_equal_frequency_prefix


class TestLongestEqualFrequencyPrefix(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(longest_equal_frequency_prefix([2, 2, 1, 1, 5, 3, 3, 5]), 7)

    def test_edges(self):
        self.assertEqual(longest_equal_frequency_prefix([]), 0)
        self.assertEqual(longest_equal_frequency_prefix([4]), 1)
        self.assertEqual(longest_equal_frequency_prefix([4, 4, 4]), 3)
        self.assertEqual(longest_equal_frequency_prefix([1, 2, 3]), 3)

    def test_against_reference(self):
        from collections import Counter
        rng = random.Random(458)
        for _ in range(140):
            a = [rng.randrange(-3, 4) for _ in range(rng.randrange(30))]
            best = 0
            for end in range(1, len(a)+1):
                for removed in range(end):
                    counts = Counter(a[:removed]+a[removed+1:end])
                    if len(set(counts.values())) <= 1:
                        best = end
                        break
            self.assertEqual(longest_equal_frequency_prefix(a), best)
