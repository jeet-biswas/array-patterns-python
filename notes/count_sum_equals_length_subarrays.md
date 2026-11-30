# Count subarrays whose sum equals their length

Subtract one from each element conceptually. A window has sum equal to length exactly when its transformed sum is zero. Equal transformed prefix sums identify all such windows, including those with signed original values.

Complexity: Expected O(n) time, O(n) space.

- [Implementation](../arrays/count_sum_equals_length_subarrays.py)
- [Tests](../tests/test_count_sum_equals_length_subarrays.py)

Run this exercise: `python -m unittest tests.test_count_sum_equals_length_subarrays -v`
