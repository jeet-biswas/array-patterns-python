# Sum lengths of all subarrays having a target sum

For each prefix sum store both its frequency and the sum of its prefix indices. At prefix index j, all matching earlier indices i contribute j-i, totaling count*j-index_sum. Query before inserting the current prefix to exclude empty windows.

Complexity: O(n) expected time, O(n) space.

- [Implementation](../arrays/sum_subarray_lengths_target_sum.py)
- [Tests](../tests/test_sum_subarray_lengths_target_sum.py)

Run this exercise: `python -m unittest tests.test_sum_subarray_lengths_target_sum -v`
