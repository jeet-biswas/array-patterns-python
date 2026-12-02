# Maximize a paired dot product by reversing one array segment

Expand every odd and even reversal center. Adding a pair of endpoints swaps their contributions to the dot product, so the change can be updated in constant time per expansion. Keep the original total as the no-reversal option.

Complexity: O(n squared) time, O(1) auxiliary space.

- [Implementation](../arrays/max_dot_product_after_reversal.py)
- [Tests](../tests/test_max_dot_product_after_reversal.py)

Run this exercise: `python -m unittest tests.test_max_dot_product_after_reversal -v`
