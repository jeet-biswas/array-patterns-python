# Find the shortest closed interval covering each query

Process queries in increasing order, adding intervals once their starts are reached. A heap orders active candidates by length, with end positions available for expiry checks. Remove expired intervals from the heap top until the shortest candidate covers the query.

Complexity: O(n log n + q log q) time, O(n + q) space.

- [Implementation](../arrays/smallest_covering_interval_lengths.py)
- [Tests](../tests/test_smallest_covering_interval_lengths.py)

Run this exercise: `python -m unittest tests.test_smallest_covering_interval_lengths -v`
