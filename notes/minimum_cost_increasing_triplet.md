# Find the cheapest strictly increasing index triplet

Fix the middle position. Find the cheapest smaller predecessor and cheapest larger successor independently; adding their costs gives the best triplet for that middle. Signed costs are allowed and missing sides are represented by None.

Complexity: O(n squared) time, O(1) auxiliary space.

- [Implementation](../arrays/minimum_cost_increasing_triplet.py)
- [Tests](../tests/test_minimum_cost_increasing_triplet.py)

Run this exercise: `python -m unittest tests.test_minimum_cost_increasing_triplet -v`
