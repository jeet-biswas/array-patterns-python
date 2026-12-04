# Count exact-product windows including signs and zeros

Maintain the product-frequency map of windows ending at the previous index. Multiply each product by the new value and add its singleton window. Equal results merge, including all products collapsing to zero. R is the largest number of distinct ending products and is at most n; exact integer costs depend on bit length.

Complexity: O(n R) expected map/arithmetic operations, O(R) integer states.

- [Implementation](../arrays/count_subarrays_product_equal.py)
- [Tests](../tests/test_count_subarrays_product_equal.py)

Run this exercise: `python -m unittest tests.test_count_subarrays_product_equal -v`
