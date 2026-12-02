# Longest subsequence with strictly increasing successive differences

Keep the best length for each final pair of indices. A third index extends the pair when its new difference is greater than the previous difference. Every pair is a valid length-two state; shorter inputs are handled directly.

Complexity: O(n cubed) time, O(n squared) space.

- [Implementation](../arrays/longest_convex_subsequence.py)
- [Tests](../tests/test_longest_convex_subsequence.py)

Run this exercise: `python -m unittest tests.test_longest_convex_subsequence -v`
