# Match two array windows allowing one unequal position

Keep common-suffix lengths with zero mismatches and with at most one mismatch. Matching values extend both states; unequal values reset the exact state and extend only the previous exact state into the one-mismatch state. Rolling rows preserve contiguous alignment.

Complexity: O(n m + n + m) time, O(m + 1) space.

- [Implementation](../arrays/longest_common_subarray_one_mismatch.py)
- [Tests](../tests/test_longest_common_subarray_one_mismatch.py)

Run this exercise: `python -m unittest tests.test_longest_common_subarray_one_mismatch -v`
