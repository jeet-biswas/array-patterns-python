# Find a target-sum pair in sorted input with constant space

Move the low pointer when the sum is too small and the high pointer when too large. On equality, move across duplicate high values to return the lexicographically smallest index pair. Sortedness is assumed.

Complexity: O(n) time, O(1) auxiliary space.

- [Implementation](../arrays/sorted_two_sum_indices.py)
- [Tests](../tests/test_sorted_two_sum_indices.py)

Run this exercise: `python -m unittest tests.test_sorted_two_sum_indices -v`
