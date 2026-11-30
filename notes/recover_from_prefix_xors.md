# Recover array values from their prefix XORs

Consecutive prefix XORs cancel all earlier elements, leaving the new element. XOR each supplied prefix with the preceding prefix, treating the prefix before the array as zero. Integer bit costs depend on value width.

Complexity: O(n) bitwise operations, O(n) output space.

- [Implementation](../arrays/recover_from_prefix_xors.py)
- [Tests](../tests/test_recover_from_prefix_xors.py)

Run this exercise: `python -m unittest tests.test_recover_from_prefix_xors -v`
