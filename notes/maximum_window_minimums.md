# Largest window minimum for every possible window length

A monotone stack finds the widest span for which each element can be a minimum. Record that value for its span length, then propagate answers from larger lengths to smaller ones because a smaller window can retain at least the same minimum.

Complexity: O(n) time, O(n) space.

- [Implementation](../arrays/maximum_window_minimums.py)
- [Tests](../tests/test_maximum_window_minimums.py)

Run this exercise: `python -m unittest tests.test_maximum_window_minimums -v`
