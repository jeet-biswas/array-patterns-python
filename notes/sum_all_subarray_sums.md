# Sum the sums of every contiguous subarray

Element i belongs to (i+1)*(n-i) nonempty subarrays, choosing the start on its left and the end on its right. Multiply each value by that contribution count. The integer result is exact.

Complexity: O(n) arithmetic operations, O(1) auxiliary space.

- [Implementation](../arrays/sum_all_subarray_sums.py)
- [Tests](../tests/test_sum_all_subarray_sums.py)

Run this exercise: `python -m unittest tests.test_sum_all_subarray_sums -v`
