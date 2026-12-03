# Count subarrays with an exact maximum-minus-minimum

Count windows whose spread is at most d, then subtract those with spread at most d-1. Each at-most pass uses monotone min and max deques to move the left boundary. A negative at-most bound contributes zero.

Complexity: O(n) time, O(n) space.

- [Implementation](../arrays/count_subarrays_exact_range.py)
- [Tests](../tests/test_count_subarrays_exact_range.py)

Run this exercise: `python -m unittest tests.test_count_subarrays_exact_range -v`
