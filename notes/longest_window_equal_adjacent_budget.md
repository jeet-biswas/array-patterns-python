# Find the longest window with limited equal-neighbor pairs

The constraint counts equal adjacent edges, not repeated values anywhere in the window. Add the new right edge and shrink from the left while too many equal edges remain. Removing a left element removes exactly its edge to the next element.

Complexity: O(n) time, O(1) space.

- [Implementation](../arrays/longest_window_equal_adjacent_budget.py)
- [Tests](../tests/test_longest_window_equal_adjacent_budget.py)

Run this exercise: `python -m unittest tests.test_longest_window_equal_adjacent_budget -v`
