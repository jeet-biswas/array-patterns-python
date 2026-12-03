# Maximize the sum of an alternating-parity subsequence

Keep the best nonempty subsequence sum ending with each parity. A new value starts a subsequence or extends the best opposite-parity subsequence. None distinguishes unreachable states from valid negative sums.

Complexity: O(n) time, O(1) space.

- [Implementation](../arrays/max_sum_alternating_parity_subsequence.py)
- [Tests](../tests/test_max_sum_alternating_parity_subsequence.py)

Run this exercise: `python -m unittest tests.test_max_sum_alternating_parity_subsequence -v`
