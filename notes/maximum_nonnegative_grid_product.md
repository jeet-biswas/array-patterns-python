# Find the greatest nonnegative grid path product

A negative cell can turn the smallest preceding product into the largest. Retain both extrema for each reachable cell, combining the up and left alternatives. Exact integers are used, so multiplication cost grows with product bit length. Return None when every complete path has negative product or there are no cells.

Complexity: O(r + r c) arithmetic operations, O(c) integer slots.

- [Implementation](../arrays/maximum_nonnegative_grid_product.py)
- [Tests](../tests/test_maximum_nonnegative_grid_product.py)

Run this exercise: `python -m unittest tests.test_maximum_nonnegative_grid_product -v`
