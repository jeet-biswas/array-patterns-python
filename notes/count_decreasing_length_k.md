# Count strictly decreasing subsequences of a fixed length

Compress values into descending ranks, so smaller ranks represent larger values. Maintain one Fenwick tree per subsequence length. Query ranks strictly below the current rank, and update lengths in descending order. k=0 counts the empty subsequence once. Counts are exact, with operand-size-dependent integer costs.

Complexity: O(n k log(n + 1)) arithmetic operations, O(n k) integer slots.

- [Implementation](../arrays/count_decreasing_length_k.py)
- [Tests](../tests/test_count_decreasing_length_k.py)

Run this exercise: `python -m unittest tests.test_count_decreasing_length_k -v`
