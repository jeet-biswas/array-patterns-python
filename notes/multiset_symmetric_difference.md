# Find the multiplicity-aware symmetric difference

Count each value in both arrays. Emit the absolute difference of its frequencies in ascending value order. Matching occurrences cancel, rather than dropping all copies of a shared value. u is the number of distinct values.

Complexity: O(n + m + u log(u + 1)) expected time, O(n + m) space.

- [Implementation](../arrays/multiset_symmetric_difference.py)
- [Tests](../tests/test_multiset_symmetric_difference.py)

Run this exercise: `python -m unittest tests.test_multiset_symmetric_difference -v`
