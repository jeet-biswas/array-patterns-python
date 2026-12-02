# Sum XOR values over every contiguous subarray

Subarray XOR is the XOR of two prefix values. At each bit, a new prefix contributes against earlier prefixes with the opposite bit. Include the initial zero prefix. B is at least one and otherwise the maximum input bit width; results are exact integers. Large-integer operation costs depend on operand bit length.

Complexity: O(nB) arithmetic/bitwise operations, O(B) auxiliary integer slots.

- [Implementation](../arrays/sum_all_subarray_xors.py)
- [Tests](../tests/test_sum_all_subarray_xors.py)

Run this exercise: `python -m unittest tests.test_sum_all_subarray_xors -v`
