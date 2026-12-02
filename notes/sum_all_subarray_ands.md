# Sum bitwise AND values over every contiguous subarray

A bit survives a subarray AND only when it is set throughout the window. Maintain the current consecutive-one run for each bit. The run length counts qualifying windows ending here, and multiplying by the bit value gives its contribution. B is the maximum bit width, at least one. Large-integer operation costs depend on operand bit length.

Complexity: O(nB) arithmetic/bitwise operations, O(B) auxiliary integer slots.

- [Implementation](../arrays/sum_all_subarray_ands.py)
- [Tests](../tests/test_sum_all_subarray_ands.py)

Run this exercise: `python -m unittest tests.test_sum_all_subarray_ands -v`
