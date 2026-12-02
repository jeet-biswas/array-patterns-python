# Sum the products of every contiguous subarray

Every subarray ending at the current element is either that singleton or an earlier ending subarray extended by the new value. Its total product contribution is value*(previous_total+1). Add these endpoint totals; signed values and zeros follow the same recurrence. Integer widths may grow with n.

Complexity: O(n) arithmetic operations, O(1) auxiliary integer slots.

- [Implementation](../arrays/sum_all_subarray_products.py)
- [Tests](../tests/test_sum_all_subarray_products.py)

Run this exercise: `python -m unittest tests.test_sum_all_subarray_products -v`
