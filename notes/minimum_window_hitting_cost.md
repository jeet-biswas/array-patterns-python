# Select minimum-cost indices hitting every fixed-width window

Chosen indices must start before the first width-w boundary, finish in the last width-w window, and have gaps at most w. A DP for the last selected index adds its cost to the smallest eligible predecessor. A monotone deque maintains that minimum; a virtual index -1 permits initial selections.

Complexity: O(n) time, O(min(n, w)) auxiliary space.

- [Implementation](../arrays/minimum_window_hitting_cost.py)
- [Tests](../tests/test_minimum_window_hitting_cost.py)

Run this exercise: `python -m unittest tests.test_minimum_window_hitting_cost -v`
