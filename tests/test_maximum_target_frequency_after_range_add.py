import random
import unittest

from arrays.maximum_target_frequency_after_range_add import maximum_target_frequency_after_range_add


class TestMaximumTargetFrequencyAfterRangeAdd(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(maximum_target_frequency_after_range_add([1, 2, 2, 1, 2], 1), 4)

    def test_edges(self):
        self.assertEqual(maximum_target_frequency_after_range_add([], 1), 0)
        self.assertEqual(maximum_target_frequency_after_range_add([3, 3], 3), 2)
        self.assertEqual(maximum_target_frequency_after_range_add([-2, -2, 4], 0), 2)

    def test_against_reference(self):
        rng = random.Random(461)
        for _ in range(120):
            a = [rng.randrange(-3, 4) for _ in range(rng.randrange(10))]
            target = rng.randrange(-3, 4)
            best = a.count(target)
            for l in range(len(a)):
                for r in range(l+1, len(a)+1):
                    for delta in {target-v for v in a[l:r]} | {0}:
                        b = a[:l]+[v+delta for v in a[l:r]]+a[r:]
                        best = max(best, b.count(target))
            self.assertEqual(maximum_target_frequency_after_range_add(a, target), best)
