# Count adjacent swaps needed to transform distinct-value arrays

Map source values to their target positions. The required swaps equal the inversion count of these positions. A Fenwick tree counts earlier positions greater than the current one. Arrays must contain the same distinct values, which need not be the index domain.

Complexity: O(n log(n + 1)) expected time, O(n) space.

- [Implementation](../arrays/adjacent_swaps_between_permutations.py)
- [Tests](../tests/test_adjacent_swaps_between_permutations.py)

Run this exercise: `python -m unittest tests.test_adjacent_swaps_between_permutations -v`
