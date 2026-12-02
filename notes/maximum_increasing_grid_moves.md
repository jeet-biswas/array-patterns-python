# Find the longest increasing path across grid columns

Start with every row reachable in column zero. Build the next column frontier from the three adjacent rows, accepting only strictly greater values. Each successful frontier advances the move count by one; an empty frontier ends the search.

Complexity: O(r + r c) time, O(r) space.

- [Implementation](../arrays/maximum_increasing_grid_moves.py)
- [Tests](../tests/test_maximum_increasing_grid_moves.py)

Run this exercise: `python -m unittest tests.test_maximum_increasing_grid_moves -v`
