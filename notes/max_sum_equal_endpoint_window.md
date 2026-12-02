# Maximum subarray sum with equal endpoint values

For each value, remember the smallest prefix sum immediately before an earlier occurrence. An occurrence at the right endpoint can subtract that stored prefix to maximize its window sum. Query before updating to require distinct endpoints and a length of at least two.

Complexity: Expected O(n) time, O(n) space.

- [Implementation](../arrays/max_sum_equal_endpoint_window.py)
- [Tests](../tests/test_max_sum_equal_endpoint_window.py)

Run this exercise: `python -m unittest tests.test_max_sum_equal_endpoint_window -v`
