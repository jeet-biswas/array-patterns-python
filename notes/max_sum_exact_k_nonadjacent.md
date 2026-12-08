# Select exactly k nonadjacent values with maximum sum

A selected current index extends a solution from two positions earlier; skipping it keeps the previous prefix optimum. Retain only these two prefix layers. None represents impossible counts so negative sums remain valid.

Complexity: O(n k) time, O(k) space for k>0.

- [Implementation](../arrays/max_sum_exact_k_nonadjacent.py)
- [Tests](../tests/test_max_sum_exact_k_nonadjacent.py)

Run this exercise: `python -m unittest tests.test_max_sum_exact_k_nonadjacent -v`
