# Minimize the sum of spreads over exactly k blocks

Use prefix dynamic programming by block count. For every block end, move its start backwards while updating the block minimum and maximum. Add the resulting spread to the optimal preceding partition. Only the previous block-count layer is needed.

Complexity: O(k n squared) time, O(n) space.

- [Implementation](../arrays/minimum_partition_sum_spreads.py)
- [Tests](../tests/test_minimum_partition_sum_spreads.py)

Run this exercise: `python -m unittest tests.test_minimum_partition_sum_spreads -v`
