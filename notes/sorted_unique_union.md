# Merge sorted arrays into a unique union

Advance the pointer with the smaller next value and append only when that value differs from the last output. Sorted-input preconditions are not checked. Each pointer advances at most its array length.

Complexity: O(n + m) time, O(n + m) output space.

- [Implementation](../arrays/sorted_unique_union.py)
- [Tests](../tests/test_sorted_unique_union.py)

Run this exercise: `python -m unittest tests.test_sorted_unique_union -v`
