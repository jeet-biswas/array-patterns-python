# Place k selections on a circle to maximize the minimum gap

Sort positions and duplicate them one circumference later. For a proposed gap, try every starting position and greedily choose the earliest next eligible point. The earliest final point leaves the largest possible closing gap. Binary search feasibility up to circumference/k. C denotes circumference.

Complexity: O(n log(n + 1) + n squared log(C + 1)) time, O(n) space.

- [Implementation](../arrays/maximum_circular_minimum_distance.py)
- [Tests](../tests/test_maximum_circular_minimum_distance.py)

Run this exercise: `python -m unittest tests.test_maximum_circular_minimum_distance -v`
