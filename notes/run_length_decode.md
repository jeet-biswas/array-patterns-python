# Expand run-length encoded integer arrays

Validate all run counts before building the output, then expand each run. Counts must be positive integers; Boolean counts are rejected. Adjacent runs with the same value are allowed. r is the number of runs and N their total length.

Complexity: O(r + N) time, O(N) output space.

- [Implementation](../arrays/run_length_decode.py)
- [Tests](../tests/test_run_length_decode.py)

Run this exercise: `python -m unittest tests.test_run_length_decode -v`
