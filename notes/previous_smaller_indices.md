# Find the nearest strictly smaller predecessor at each index

Maintain indices with strictly increasing values. Remove values at least as large as the current one; they cannot be its answer or help future values before the current, closer index. The surviving top is the nearest strictly smaller predecessor.

Complexity: O(n) time, O(n) space.

- [Implementation](../arrays/previous_smaller_indices.py)
- [Tests](../tests/test_previous_smaller_indices.py)

Run this exercise: `python -m unittest tests.test_previous_smaller_indices -v`
