# Count windows with equal zero, one, and two counts

A prefix is summarized by two count differences against zero. Every earlier identical state creates one balanced window ending here. Count the initial empty prefix once; update the frequency only after adding its contribution.

Complexity: O(n) expected time, O(n) space.

- [Implementation](../arrays/count_balanced_ternary_subarrays.py)
- [Tests](../tests/test_count_balanced_ternary_subarrays.py)

Run this exercise: `python -m unittest tests.test_count_balanced_ternary_subarrays -v`
