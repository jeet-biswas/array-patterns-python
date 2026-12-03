# Find the nearest target distance at every index

A left-to-right sweep supplies the nearest target on the left; a right-to-left sweep improves it using the nearest target on the right. Missing targets yield None at every position.

Complexity: O(n) time and output space.

- [Implementation](../arrays/nearest_target_distances.py)
- [Tests](../tests/test_nearest_target_distances.py)

Run this exercise: `python -m unittest tests.test_nearest_target_distances -v`
