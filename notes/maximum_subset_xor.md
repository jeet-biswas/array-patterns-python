# Find the maximum XOR of any index subset

Reduce each value against basis vectors indexed by their highest set bit. Keep an independent vector when a new pivot appears. Starting from zero, consider pivots from high to low and XOR a vector exactly when it improves the result. B is the maximum input bit width; operation costs depend on integer size.

Complexity: O(n (B + 1)) bitwise/comparison operations, O(B + 1) integer slots.

- [Implementation](../arrays/maximum_subset_xor.py)
- [Tests](../tests/test_maximum_subset_xor.py)

Run this exercise: `python -m unittest tests.test_maximum_subset_xor -v`
