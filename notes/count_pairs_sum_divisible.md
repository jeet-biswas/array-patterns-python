# Count index pairs with a divisible sum

For each remainder r, all earlier values with remainder (-r) modulo m form a valid pair. Query before inserting to avoid pairing an index with itself. This handles zero and half-modulus remainders without separate cases.

Complexity: O(n) expected time, O(min(n, m)) space.

- [Implementation](../arrays/count_pairs_sum_divisible.py)
- [Tests](../tests/test_count_pairs_sum_divisible.py)

Run this exercise: `python -m unittest tests.test_count_pairs_sum_divisible -v`
