# Maximum sum of exactly k disjoint nonempty subarrays

For each group count, keep the best total ending at the current position and the best total anywhere in the processed prefix. A new value extends the active final block or starts a new block after the previous group count. Descending updates prevent same-index reuse.

Complexity: O(nk) time, O(k) space.

- [Implementation](../arrays/max_sum_k_disjoint_subarrays.py)
- [Tests](../tests/test_max_sum_k_disjoint_subarrays.py)

Run this exercise: `python -m unittest tests.test_max_sum_k_disjoint_subarrays -v`
