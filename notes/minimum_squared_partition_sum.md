# Minimize squared segment sums over exactly k blocks

Compute prefix sums so each segment sum is available in constant arithmetic operations. A partition DP tries every start for its last block and adds the squared segment sum. Signed values are allowed, so greedy balancing is not assumed. Exact squared-integer costs depend on operand bit length.

Complexity: O(k n squared) arithmetic operations, O(n) integer slots.

- [Implementation](../arrays/minimum_squared_partition_sum.py)
- [Tests](../tests/test_minimum_squared_partition_sum.py)

Run this exercise: `python -m unittest tests.test_minimum_squared_partition_sum -v`
