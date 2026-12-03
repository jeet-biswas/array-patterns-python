# Count fixed-size index subsets with a target sum

Maintain a sum-frequency map for every selected count, updating counts from high to low so each index is used once. Signed values are allowed. R bounds the number of distinct sums in any layer. Counts are exact; their bit length affects arithmetic cost.

Complexity: O(n k R) expected arithmetic/map operations, O(k R) integer slots.

- [Implementation](../arrays/count_fixed_size_subset_sums.py)
- [Tests](../tests/test_count_fixed_size_subset_sums.py)

Run this exercise: `python -m unittest tests.test_count_fixed_size_subset_sums -v`
