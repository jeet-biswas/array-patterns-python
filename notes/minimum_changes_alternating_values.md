# Minimize replacements to alternate two distinct values

Count values independently at even and odd indices. An optimal retained value on each parity must be among its two most frequent values: if the top values conflict, one side can choose its runner-up. Include an unused-value candidate for an empty or single-valued parity.

Complexity: O(n) expected time and space.

- [Implementation](../arrays/minimum_changes_alternating_values.py)
- [Tests](../tests/test_minimum_changes_alternating_values.py)

Run this exercise: `python -m unittest tests.test_minimum_changes_alternating_values -v`
