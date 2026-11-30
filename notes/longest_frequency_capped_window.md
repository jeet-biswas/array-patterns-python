# Longest window with every value frequency at most k

An incoming element is the only value whose count can newly exceed the limit. Shrink the left boundary until that count is legal again, preserving the longest valid suffix at the current endpoint.

Complexity: Expected O(n) time, O(n) space.

- [Implementation](../arrays/longest_frequency_capped_window.py)
- [Tests](../tests/test_longest_frequency_capped_window.py)

Run this exercise: `python -m unittest tests.test_longest_frequency_capped_window -v`
