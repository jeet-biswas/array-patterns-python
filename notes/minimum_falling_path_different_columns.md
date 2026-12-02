# Minimize a falling path with different consecutive columns

Keep the smallest and second-smallest preceding costs, with distinct column indices. Each cell uses the smallest cost outside its column. Equal minima remain separate candidates. A multirow single-column grid has no feasible path.

Complexity: O(r + r c) time, O(c) space.

- [Implementation](../arrays/minimum_falling_path_different_columns.py)
- [Tests](../tests/test_minimum_falling_path_different_columns.py)

Run this exercise: `python -m unittest tests.test_minimum_falling_path_different_columns -v`
