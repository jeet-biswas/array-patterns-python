# Find nearest target distances around a circular array

Start from one target and sweep a full circle in each direction. Track the number of steps since the latest target. Taking the smaller directional distance gives the shortest circular route; no target gives None entries.

Complexity: O(n) time and output space.

- [Implementation](../arrays/circular_target_distances.py)
- [Tests](../tests/test_circular_target_distances.py)

Run this exercise: `python -m unittest tests.test_circular_target_distances -v`
