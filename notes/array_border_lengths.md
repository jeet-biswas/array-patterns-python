# Find all proper prefix-suffix border lengths

Compute the prefix-function for the array. Follow failure links from the longest border of the whole array to enumerate every shorter border, then reverse the lengths into ascending order. Borders must be nonempty and shorter than the full array.

Complexity: O(n) time and space.

- [Implementation](../arrays/array_border_lengths.py)
- [Tests](../tests/test_array_border_lengths.py)

Run this exercise: `python -m unittest tests.test_array_border_lengths -v`
