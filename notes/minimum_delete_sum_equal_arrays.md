# Minimize deleted value sums to make two arrays equal

Deleting an element costs its nonnegative value. Prefix DP can delete either last element or retain equal last elements together. Rolling rows suffice. Nonnegative costs mean matching equal values never hurts.

Complexity: O((n + 1)(m + 1)) time, O(m + 1) space.

- [Implementation](../arrays/minimum_delete_sum_equal_arrays.py)
- [Tests](../tests/test_minimum_delete_sum_equal_arrays.py)

Run this exercise: `python -m unittest tests.test_minimum_delete_sum_equal_arrays -v`
