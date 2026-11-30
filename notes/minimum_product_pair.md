# Smallest product of two distinct-index values

Keep the two smallest and two largest values. A minimum product uses the two smallest nonnegative values, two negative values closest to zero, or a negative minimum with a positive maximum. Evaluating these endpoint candidates covers all sign cases.

Complexity: O(n) time, O(1) auxiliary space.

- [Implementation](../arrays/minimum_product_pair.py)
- [Tests](../tests/test_minimum_product_pair.py)

Run this exercise: `python -m unittest tests.test_minimum_product_pair -v`
