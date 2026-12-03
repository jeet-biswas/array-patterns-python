# Count strict mountain index subsequences

Count increasing subsequences ending at each peak and decreasing subsequences starting there. Remove the singleton from each count, then multiply to choose two nonempty arms independently. Strict comparisons ensure a unique peak, so no subsequence is counted twice. Counts are exact; large-integer costs grow with bit length.

Complexity: O(n squared) arithmetic operations, O(n) integer slots.

- [Implementation](../arrays/count_bitonic_subsequences.py)
- [Tests](../tests/test_count_bitonic_subsequences.py)

Run this exercise: `python -m unittest tests.test_count_bitonic_subsequences -v`
