# Compute sliding sums with weights one through the window width

Moving a window right reduces each retained element's weight by one and introduces a new element with weight k. Subtract the old ordinary window sum and add k times the new element to update the weighted sum in constant time.

Complexity: O(n) time, O(n) output space.

- [Implementation](../arrays/sliding_position_weighted_sums.py)
- [Tests](../tests/test_sliding_position_weighted_sums.py)

Run this exercise: `python -m unittest tests.test_sliding_position_weighted_sums -v`
