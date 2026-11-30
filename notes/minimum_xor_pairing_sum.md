# Pair two arrays to minimize their total XOR cost

Fix the first array's order and let a bitmask record which second-array indices are assigned. Its population count gives the next first-array index. Try every unused partner and memoize the cheapest continuation. Intended for small arrays; XOR bit costs depend on value width.

Complexity: O(n 2^n) state transitions, O(2^n) space.

- [Implementation](../arrays/minimum_xor_pairing_sum.py)
- [Tests](../tests/test_minimum_xor_pairing_sum.py)

Run this exercise: `python -m unittest tests.test_minimum_xor_pairing_sum -v`
