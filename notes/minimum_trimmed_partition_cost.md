# Partition an array with duplicate penalties

For every prefix, grow its final segment backwards while tracking frequencies. A second occurrence adds two penalty units; later occurrences add one. Combine that penalty and the base cost with the optimal preceding prefix.

Complexity: O(n²) time, O(n) space.

- [Implementation](../arrays/minimum_trimmed_partition_cost.py)
- [Tests](../tests/test_minimum_trimmed_partition_cost.py)

Run this exercise: `python -m unittest tests.test_minimum_trimmed_partition_cost -v`
