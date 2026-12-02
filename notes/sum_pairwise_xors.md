# Sum XOR values across all unordered index pairs

At a given bit, exactly ones*(n-ones) unordered pairs differ. Multiply this count by the bit value and sum across bit positions. Repeated array values still represent separate indices. B is the maximum input bit width. Large-integer operation costs depend on operand bit length.

Complexity: O(nB) arithmetic/bitwise operations, O(1) auxiliary integer slots.

- [Implementation](../arrays/sum_pairwise_xors.py)
- [Tests](../tests/test_sum_pairwise_xors.py)

Run this exercise: `python -m unittest tests.test_sum_pairwise_xors -v`
