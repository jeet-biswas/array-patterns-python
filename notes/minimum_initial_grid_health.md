# Find the initial health needed for a grid path

Work backwards from the destination. A cell must leave enough health for its cheaper successor and must itself be entered with positive health. The recurrence max(1, successor_requirement - cell_value) keeps one rolling row. Movement is only right or down.

Complexity: O(r + r c) time, O(c) space.

- [Implementation](../arrays/minimum_initial_grid_health.py)
- [Tests](../tests/test_minimum_initial_grid_health.py)

Run this exercise: `python -m unittest tests.test_minimum_initial_grid_health -v`
