# Count negative, zero, and positive subarray products

Within each zero-free block, equal prefix sign parities give positive products and unequal parities give negative products. A zero resets parity frequencies. Subtract both nonzero counts from the number of all windows to obtain the zero count; no large products are formed.

Complexity: O(n) time, O(1) space.

- [Implementation](../arrays/subarray_product_sign_counts.py)
- [Tests](../tests/test_subarray_product_sign_counts.py)

Run this exercise: `python -m unittest tests.test_subarray_product_sign_counts -v`
