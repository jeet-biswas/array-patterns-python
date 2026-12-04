# Count pairs whose absolute difference lies in an interval

Sort values and count pairs with distance at most a bound using a sliding left pointer. Every prior index in the current window forms one pair with the right endpoint. Subtract counts below the lower bound from counts at the upper bound. Index multiplicities are retained.

Complexity: O(n log(n + 1)) time, O(n) space.

- [Implementation](../arrays/count_pairs_difference_interval.py)
- [Tests](../tests/test_count_pairs_difference_interval.py)

Run this exercise: `python -m unittest tests.test_count_pairs_difference_interval -v`
