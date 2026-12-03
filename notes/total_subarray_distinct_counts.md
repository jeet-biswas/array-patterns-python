# Sum the distinct-value counts of all subarrays

Charge each distinct value in a window to its first occurrence in that window. If a value was last seen at p and occurs now at i, there are i-p valid starts and n-i possible ends. Their product is this occurrence's contribution.

Complexity: O(n) expected time, O(n) space.

- [Implementation](../arrays/total_subarray_distinct_counts.py)
- [Tests](../tests/test_total_subarray_distinct_counts.py)

Run this exercise: `python -m unittest tests.test_total_subarray_distinct_counts -v`
