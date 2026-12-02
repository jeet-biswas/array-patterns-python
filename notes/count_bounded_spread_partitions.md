# Count contiguous partitions whose blocks have bounded value spread

Maintain the earliest valid start of the current endpoint using min/max deques. Any later start also gives a valid final block. Prefix sums of partition counts combine every eligible prior boundary in constant time. Counts are exact, with one empty partition.

Complexity: O(n) deque/arithmetic operations, O(n) space.

- [Implementation](../arrays/count_bounded_spread_partitions.py)
- [Tests](../tests/test_count_bounded_spread_partitions.py)

Run this exercise: `python -m unittest tests.test_count_bounded_spread_partitions -v`
