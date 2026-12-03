# Find the permutation cycle length containing each index

Walk each unvisited cycle once, collect its members, then assign its length to every member. A permutation has no tails leading into other cycles, so every new walk closes at its starting index.

Complexity: O(n) expected time and space.

- [Implementation](../arrays/permutation_cycle_lengths.py)
- [Tests](../tests/test_permutation_cycle_lengths.py)

Run this exercise: `python -m unittest tests.test_permutation_cycle_lengths -v`
