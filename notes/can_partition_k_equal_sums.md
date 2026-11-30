# Partition positive array elements into k equal-sum groups

Use a bitmask DP whose state stores the partially filled group sum. Adding an unused value must not exceed the target; reaching the target resets the partial sum to zero. Positive values guarantee nonempty completed groups. Intended for small arrays.

Complexity: O(n 2^n) time, O(2^n) space.

- [Implementation](../arrays/can_partition_k_equal_sums.py)
- [Tests](../tests/test_can_partition_k_equal_sums.py)

Run this exercise: `python -m unittest tests.test_can_partition_k_equal_sums -v`
