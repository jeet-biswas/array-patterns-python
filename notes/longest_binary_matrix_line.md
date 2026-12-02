# Find the longest straight line of ones

Track horizontal runs within a row and rolling vertical, diagonal, and anti-diagonal runs between rows. A zero resets the corresponding runs. Separate previous and current diagonal arrays prevent the same row from feeding itself.

Complexity: O(r + r c) time, O(c) space.

- [Implementation](../arrays/longest_binary_matrix_line.py)
- [Tests](../tests/test_longest_binary_matrix_line.py)

Run this exercise: `python -m unittest tests.test_longest_binary_matrix_line -v`
