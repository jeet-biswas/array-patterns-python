# Longest subsequence with bounded changes between successive values

For each endpoint, extend the longest earlier subsequence whose final value differs by at most the limit. The array order is preserved, but values may rise or fall. Initialize every endpoint as a singleton.

Complexity: O(n squared) time, O(n) space.

- [Implementation](../arrays/longest_bounded_step_subsequence.py)
- [Tests](../tests/test_longest_bounded_step_subsequence.py)

Run this exercise: `python -m unittest tests.test_longest_bounded_step_subsequence -v`
