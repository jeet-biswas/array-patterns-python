# Maximum subarray sum with a minimum required length

For each right endpoint, all starts at least k positions earlier are eligible. Maintain their minimum prefix sum as new starts become eligible, then subtract it from the current prefix. This handles negative sums without an empty-window shortcut.

Complexity: O(n) time, O(n) space.

- [Implementation](../arrays/maximum_sum_at_least_length.py)
- [Tests](../tests/test_maximum_sum_at_least_length.py)

Run this exercise: `python -m unittest tests.test_maximum_sum_at_least_length -v`
