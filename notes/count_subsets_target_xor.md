# Count index subsets with a requested XOR result

Maintain the number of subsets producing each XOR. A new element either remains unchosen or toggles its bits in every previously reachable state. Copy the previous layer to avoid using an index repeatedly. R is the number of reachable XOR results; counts are exact big integers.

Complexity: Expected O(nR) map/bitwise operations, O(R) states.

- [Implementation](../arrays/count_subsets_target_xor.py)
- [Tests](../tests/test_count_subsets_target_xor.py)

Run this exercise: `python -m unittest tests.test_count_subsets_target_xor -v`
