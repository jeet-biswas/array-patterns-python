# Find the smallest positive sum no subset can form

After processing smaller values, suppose every sum below missing is representable. A next value at most missing extends coverage through missing+value-1. A larger next value leaves missing unreachable even using later values. Strictly positive inputs are required.

Complexity: O(n log(n + 1)) time, O(n) space.

- [Implementation](../arrays/smallest_unrepresentable_subset_sum.py)
- [Tests](../tests/test_smallest_unrepresentable_subset_sum.py)

Run this exercise: `python -m unittest tests.test_smallest_unrepresentable_subset_sum -v`
