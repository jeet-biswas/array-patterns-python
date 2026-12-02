# Select distinct values from distinct rows

Map each distinct value to its eligible rows, then process each value once. A subset DP records the used rows. Copy each layer before assigning this value so it cannot be selected twice. N is the total cell count, r the row count, and u the distinct value count; intended for small r.

Complexity: O(N + u r 2^r) expected time, O(u r + 2^r) space.

- [Implementation](../arrays/max_unique_row_selection_sum.py)
- [Tests](../tests/test_max_unique_row_selection_sum.py)

Run this exercise: `python -m unittest tests.test_max_unique_row_selection_sum -v`
