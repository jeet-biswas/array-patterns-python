# Encode consecutive equal-value runs

Scan once, extending the last (value,count) pair when the next value matches. Equal values separated by other values form separate runs. Empty input has no runs.

Complexity: O(n) time, O(n) output space.

- [Implementation](../arrays/run_length_encode.py)
- [Tests](../tests/test_run_length_encode.py)

Run this exercise: `python -m unittest tests.test_run_length_encode -v`
