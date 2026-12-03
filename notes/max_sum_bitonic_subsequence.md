# Maximize a strict mountain subsequence sum

Compute best increasing and decreasing sums ending and starting at every peak. Separately retain sums that use at least two elements on each side, so negative values cannot silently remove a required arm. Join the two arms and subtract the shared peak once.

Complexity: O(n squared) time, O(n) space.

- [Implementation](../arrays/max_sum_bitonic_subsequence.py)
- [Tests](../tests/test_max_sum_bitonic_subsequence.py)

Run this exercise: `python -m unittest tests.test_max_sum_bitonic_subsequence -v`
