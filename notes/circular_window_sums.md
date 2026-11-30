# Sum fixed-width windows starting at every circular position

Compute the first window sum, then slide around the circle by subtracting the departing element and adding the entering element at a modular index. Width is at most n, so no position is repeated within a window.

Complexity: O(n) time, O(n) output space.

- [Implementation](../arrays/circular_window_sums.py)
- [Tests](../tests/test_circular_window_sums.py)

Run this exercise: `python -m unittest tests.test_circular_window_sums -v`
