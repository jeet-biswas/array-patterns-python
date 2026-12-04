# Maximize k disjoint window sums with a minimum length

For each selected-window count, scan possible ends. A start becomes eligible when it is at least the minimum length behind the end. Keep the largest previous-layer score minus the prefix sum at an eligible start. This makes every end transition constant time while allowing gaps and adjacent windows.

Complexity: O(k n) time, O(n) space.

- [Implementation](../arrays/maximum_sum_k_min_length_windows.py)
- [Tests](../tests/test_maximum_sum_k_min_length_windows.py)

Run this exercise: `python -m unittest tests.test_maximum_sum_k_min_length_windows -v`
