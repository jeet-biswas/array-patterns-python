# Count visible height pairs allowing equal-height intermediates

Use a decreasing stack of height groups with multiplicities. A taller incoming height sees all popped shorter groups. An equal height sees every member of its group and the nearest taller height behind it, if present. The visibility rule allows intermediate heights equal to the shorter endpoint.

Complexity: O(n) time, O(n) space.

- [Implementation](../arrays/count_visible_height_pairs.py)
- [Tests](../tests/test_count_visible_height_pairs.py)

Run this exercise: `python -m unittest tests.test_count_visible_height_pairs -v`
