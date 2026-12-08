# Find the longest palindromic index subsequence

Process interval left endpoints backwards with one rolling row. Equal endpoints add two to the inner optimum; unequal endpoints discard either boundary. Save the old diagonal entry before overwriting the row.

Complexity: O(n squared) time, O(n) space.

- [Implementation](../arrays/longest_palindromic_subsequence_length.py)
- [Tests](../tests/test_longest_palindromic_subsequence_length.py)

Run this exercise: `python -m unittest tests.test_longest_palindromic_subsequence_length -v`
