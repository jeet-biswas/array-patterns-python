# Maximize row selections with column movement costs

Sweep previous-row scores left to right and right to left, losing one point per column moved. Their maximum gives the best predecessor for each cell without inspecting every predecessor separately. Rows must be rectangular; empty grids return None.

Complexity: O(r + r c) time, O(c) space.

- [Implementation](../arrays/max_matrix_points_movement.py)
- [Tests](../tests/test_max_matrix_points_movement.py)

Run this exercise: `python -m unittest tests.test_max_matrix_points_movement -v`
