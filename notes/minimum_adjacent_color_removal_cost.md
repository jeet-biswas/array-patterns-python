# Remove adjacent equal colors at minimum deletion cost

Within each original equal-color run, at most one element can remain. Keeping the most expensive element minimizes that run's deletion cost. Retaining one from every run leaves neighboring colors different, meeting the lower bound independently for all runs.

Complexity: O(n) time, O(1) auxiliary space.

- [Implementation](../arrays/minimum_adjacent_color_removal_cost.py)
- [Tests](../tests/test_minimum_adjacent_color_removal_cost.py)

Run this exercise: `python -m unittest tests.test_minimum_adjacent_color_removal_cost -v`
