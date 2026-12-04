# Minimize the largest spread across exactly k contiguous blocks

Binary search the permitted max-minus-min spread. Greedily extend each block until the next value would violate the limit, minimizing the number of blocks. If at most k blocks suffice, splitting them can reach exactly k without increasing any spread. D is the full-array range.

Complexity: O(n log(D + 2)) time, O(1) space.

- [Implementation](../arrays/minimum_partition_max_spread.py)
- [Tests](../tests/test_minimum_partition_max_spread.py)

Run this exercise: `python -m unittest tests.test_minimum_partition_max_spread -v`
