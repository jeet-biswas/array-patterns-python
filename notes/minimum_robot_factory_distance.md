# Assign line positions to capacity-limited factories at minimum distance

Sort robots and factories by position. Crossing assignments can be uncrossed without increasing absolute distance, so each factory receives a contiguous block of the sorted robots. DP over factories and assigned robot counts chooses each block length up to the factory capacity.

Complexity: O(n log n + m log m + mn squared) time, O(n + m) space.

- [Implementation](../arrays/minimum_robot_factory_distance.py)
- [Tests](../tests/test_minimum_robot_factory_distance.py)

Run this exercise: `python -m unittest tests.test_minimum_robot_factory_distance -v`
