# Count index pairs increasing in both arrays

Process paired coordinates in index order. An offline-built two-dimensional Fenwick structure counts earlier points strictly below the current point in both coordinates. Each outer node stores sorted second coordinates and an inner Fenwick tree. Query before insertion, and use strict lower bounds to exclude ties.

Complexity: O(n log²(n + 1)) expected time, O(n log(n + 1)) space.

- [Implementation](../arrays/dominance_pair_count.py)
- [Tests](../tests/test_dominance_pair_count.py)

Run this exercise: `python -m unittest tests.test_dominance_pair_count -v`
