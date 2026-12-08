# Maximize a subarray sum after removing every copy of one value

Try removing each distinct value, plus an unchanged baseline. Stream each resulting array through Kadane's recurrence, skipping deleted entries without breaking the current segment. Deletion may join formerly separated values. u is the distinct value count.

Complexity: O(n (u + 1)) expected time, O(u) space.

- [Implementation](../arrays/max_sum_after_value_removal.py)
- [Tests](../tests/test_max_sum_after_value_removal.py)

Run this exercise: `python -m unittest tests.test_max_sum_after_value_removal -v`
