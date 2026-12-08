# Find the longest repeated window with disjoint occurrences

Match suffixes ending at two different positions using rolling DP rows. Cap each common-suffix length by the distance between endpoints so its two occurrences cannot overlap. Return only the largest feasible length.

Complexity: O(n squared) time, O(n) space.

- [Implementation](../arrays/longest_repeated_nonoverlapping_subarray.py)
- [Tests](../tests/test_longest_repeated_nonoverlapping_subarray.py)

Run this exercise: `python -m unittest tests.test_longest_repeated_nonoverlapping_subarray -v`
