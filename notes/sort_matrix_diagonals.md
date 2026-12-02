# Sort every downward-right matrix diagonal

Every diagonal starts in the first column or the top row. Collect, sort, and write it into a new matrix. No cells belong to two diagonals. Empty-row shapes are preserved.

Complexity: O(r + r c log(min(r, c) + 1)) time, O(r + r c) space including output.

- [Implementation](../arrays/sort_matrix_diagonals.py)
- [Tests](../tests/test_sort_matrix_diagonals.py)

Run this exercise: `python -m unittest tests.test_sort_matrix_diagonals -v`
