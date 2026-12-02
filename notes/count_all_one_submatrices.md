# Count every all-one submatrix

Treat each row as the bottom edge and maintain consecutive-one heights. For each right endpoint, a monotone stack groups suffixes by their minimum height. The running sum of suffix minima counts all rectangles ending at this column and bottom row.

Complexity: O(r + r c) time, O(c) space.

- [Implementation](../arrays/count_all_one_submatrices.py)
- [Tests](../tests/test_count_all_one_submatrices.py)

Run this exercise: `python -m unittest tests.test_count_all_one_submatrices -v`
