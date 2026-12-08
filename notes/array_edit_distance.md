# Compute insertion, deletion, and substitution distance between arrays

Use rolling Levenshtein rows. Equal values copy the diagonal cost; otherwise add one to the cheapest deletion, insertion, or substitution. Place the shorter array on the column axis to bound memory.

Complexity: O((n + 1)(m + 1)) time, O(min(n, m) + 1) space.

- [Implementation](../arrays/array_edit_distance.py)
- [Tests](../tests/test_array_edit_distance.py)

Run this exercise: `python -m unittest tests.test_array_edit_distance -v`
