# Order values by increasing frequency with descending ties

Count occurrences once, then sort by frequency and negative value. Less frequent values come first; larger values break equal-frequency ties. Every original occurrence remains in the result.

Complexity: O(n log(n + 1)) expected time, O(n) space.

- [Implementation](../arrays/sort_by_frequency.py)
- [Tests](../tests/test_sort_by_frequency.py)

Run this exercise: `python -m unittest tests.test_sort_by_frequency -v`
