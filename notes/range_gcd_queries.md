# Answer static range GCD queries with a sparse table

Build GCDs for every power-of-two interval length. Cover a query by two potentially overlapping blocks of its largest fitting power of two. Repeated elements do not change a GCD, so overlap is valid. Empty ranges return zero; signed values are normalized.

Complexity: O(n log(n + 1) + q) GCD operations, O(n log(n + 1) + q) space.

- [Implementation](../arrays/range_gcd_queries.py)
- [Tests](../tests/test_range_gcd_queries.py)

Run this exercise: `python -m unittest tests.test_range_gcd_queries -v`
