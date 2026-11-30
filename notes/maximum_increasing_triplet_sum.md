# Largest sum of exactly three increasing subsequence values

Treat each position as the middle. A maximum Fenwick tree over compressed values finds the largest strictly smaller value to its left, while a suffix maximum gives the best possible larger value to its right. None represents missing candidates so negative valid sums are preserved.

Complexity: O(n log(n + 1)) time, O(n) space.

- [Implementation](../arrays/maximum_increasing_triplet_sum.py)
- [Tests](../tests/test_maximum_increasing_triplet_sum.py)

Run this exercise: `python -m unittest tests.test_maximum_increasing_triplet_sum -v`
