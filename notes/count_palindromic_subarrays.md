# Count all palindromic array windows

Use separate Manacher radius arrays for odd and even centers. Mirror a known radius inside the rightmost palindrome, then extend only beyond the known boundary. Sum the radii because each unit of radius represents one palindrome at that center.

Complexity: O(n) time and space.

- [Implementation](../arrays/count_palindromic_subarrays.py)
- [Tests](../tests/test_count_palindromic_subarrays.py)

Run this exercise: `python -m unittest tests.test_count_palindromic_subarrays -v`
