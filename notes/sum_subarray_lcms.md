# Sum the LCM of every contiguous subarray

Maintain frequencies of LCMs for windows ending at the current position. Extending through a new value applies LCM to every old state and merges duplicates. Zero makes the LCM zero. R is at most n; exact LCMs can be large, so arithmetic costs depend on operand size.

Complexity: O(n R) expected map/LCM operations, O(R) integer states.

- [Implementation](../arrays/sum_subarray_lcms.py)
- [Tests](../tests/test_sum_subarray_lcms.py)

Run this exercise: `python -m unittest tests.test_sum_subarray_lcms -v`
