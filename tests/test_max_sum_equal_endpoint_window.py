import random
import unittest

from arrays.max_sum_equal_endpoint_window import max_sum_equal_endpoint_window


class TestMaxSumEqualEndpointWindow(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(max_sum_equal_endpoint_window([2, -1, 2, 5, 2]), 10)

    def test_edges(self):
        self.assertIsNone(max_sum_equal_endpoint_window([1, 2, 3]))
        self.assertEqual(max_sum_equal_endpoint_window([-2, -2]), -4)

    def test_against_reference(self):
        rng = random.Random(362)
        for _ in range(160):
            a = [rng.randrange(-5, 6) for _ in range(rng.randrange(20))]
            expected = max((sum(a[i:j]) for i in range(len(a)) for j in range(i+2, len(a)+1) if a[i] == a[j-1]), default=None)
            self.assertEqual(max_sum_equal_endpoint_window(a), expected)
