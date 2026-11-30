# Longest subarray with average at least an integer threshold

Subtract the threshold from each value and build prefix sums. A qualifying window needs its ending prefix at least its starting prefix. Store decreasing prefix minima, then scan endpoints backward, popping every start that now qualifies; its furthest valid endpoint is processed first.

Complexity: O(n) time, O(n) space.

- [Implementation](../arrays/longest_average_threshold_window.py)
- [Tests](../tests/test_longest_average_threshold_window.py)

Run this exercise: `python -m unittest tests.test_longest_average_threshold_window -v`
