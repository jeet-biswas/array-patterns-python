# Sum bitwise OR values over every contiguous subarray

For each bit, retain its most recent set position. At right endpoint i, precisely last_position+1 starting positions produce a window containing that bit. Add that count times the bit value. B is the maximum input bit width, at least one. Large-integer operation costs depend on operand bit length.

Complexity: O(nB) arithmetic/bitwise operations, O(B) auxiliary integer slots.

- [Implementation](../arrays/sum_all_subarray_ors.py)
- [Tests](../tests/test_sum_all_subarray_ors.py)

Run this exercise: `python -m unittest tests.test_sum_all_subarray_ors -v`
