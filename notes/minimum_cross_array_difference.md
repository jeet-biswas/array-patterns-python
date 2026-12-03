# Find the smallest difference between two arrays

Sort copies and walk two pointers. After inspecting a pair, advance the smaller value because moving the larger can only increase its difference from the smaller one. Equality ends the search optimally.

Complexity: O(n log(n + 1) + m log(m + 1)) time, O(n + m) space.

- [Implementation](../arrays/minimum_cross_array_difference.py)
- [Tests](../tests/test_minimum_cross_array_difference.py)

Run this exercise: `python -m unittest tests.test_minimum_cross_array_difference -v`
