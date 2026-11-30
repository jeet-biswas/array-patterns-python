import random
import unittest

from arrays.can_partition_k_equal_sums import can_partition_k_equal_sums


class TestCanPartitionKEqualSums(unittest.TestCase):
    def test_examples(self):
        self.assertTrue(can_partition_k_equal_sums([4, 3, 2, 3, 5, 2, 1], 4))
        self.assertFalse(can_partition_k_equal_sums([1, 2, 3, 4], 3))

    def test_edges(self):
        self.assertFalse(can_partition_k_equal_sums([], 1))
        self.assertTrue(can_partition_k_equal_sums([2, 2], 2))
        with self.assertRaises(ValueError): can_partition_k_equal_sums([0], 1)
        with self.assertRaises(ValueError): can_partition_k_equal_sums([], 0)

    def test_against_reference(self):
        rng = random.Random(346)
        for _ in range(100):
            a = [rng.randrange(1, 7) for _ in range(rng.randrange(1, 9))]
            k = rng.randrange(1, 5)
            target = sum(a)//k
            buckets = [0]*k
            def assign(i):
                if i == len(a): return all(x == target for x in buckets)
                seen = set()
                for j in range(k):
                    if buckets[j] in seen: continue
                    seen.add(buckets[j])
                    if buckets[j]+a[i] <= target:
                        buckets[j] += a[i]
                        found = assign(i+1)
                        buckets[j] -= a[i]
                        if found: return True
                return False
            expected = sum(a) % k == 0 and k <= len(a) and assign(0)
            self.assertEqual(can_partition_k_equal_sums(a, k), expected)
