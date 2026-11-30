# Find the earliest-starting interval at or beyond each end

Sort (start,original-index) pairs. A lower-bound search for each end finds the smallest eligible start; sorting by index inside equal starts provides a deterministic tie break. Results refer to the original input order.

Complexity: O(n log(n + 1)) time, O(n) space.

- [Implementation](../arrays/right_interval_indices.py)
- [Tests](../tests/test_right_interval_indices.py)

Run this exercise: `python -m unittest tests.test_right_interval_indices -v`
