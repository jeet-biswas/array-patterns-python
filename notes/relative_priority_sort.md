# Sort by a specified value priority

Assign each priority value its first rank, ignoring later repetitions. Sort listed values by that rank and unlisted values numerically after them. p is the priority-array length.

Complexity: O(p + n log(n + 1)) expected time, O(p + n) space.

- [Implementation](../arrays/relative_priority_sort.py)
- [Tests](../tests/test_relative_priority_sort.py)

Run this exercise: `python -m unittest tests.test_relative_priority_sort -v`
