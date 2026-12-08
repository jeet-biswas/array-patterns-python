# Locate the longest palindromic array window

Expand around each element and each gap to cover odd and even palindromes. Compare candidates by length then earliest start. Every nonempty palindrome has exactly one such center.

Complexity: O(n squared) time, O(1) auxiliary space.

- [Implementation](../arrays/longest_palindromic_subarray.py)
- [Tests](../tests/test_longest_palindromic_subarray.py)

Run this exercise: `python -m unittest tests.test_longest_palindromic_subarray -v`
