# Find the largest zero-sum submatrix area

Fix a top and bottom row and compress their columns into sums. A repeated prefix sum identifies a zero-sum column interval. Keeping its earliest position maximizes width, then multiplying by the fixed height gives the rectangle area. Hash operations have expected constant cost.

Complexity: O(r + r² c) expected time, O(c) space.

- [Implementation](../arrays/largest_zero_sum_submatrix_area.py)
- [Tests](../tests/test_largest_zero_sum_submatrix_area.py)

Run this exercise: `python -m unittest tests.test_largest_zero_sum_submatrix_area -v`
