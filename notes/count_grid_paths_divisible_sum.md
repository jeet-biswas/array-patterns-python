# Count grid paths with a divisible sum

For each cell, keep counts for every path-sum remainder modulo k. Shift the incoming top and left distributions by the cell value. Rolling columns retain the preceding row while the left entry already represents the current row. Counts are exact; large-integer operation costs grow with count size.

Complexity: O(r + r c k) arithmetic operations, O(c k) integer slots.

- [Implementation](../arrays/count_grid_paths_divisible_sum.py)
- [Tests](../tests/test_count_grid_paths_divisible_sum.py)

Run this exercise: `python -m unittest tests.test_count_grid_paths_divisible_sum -v`
