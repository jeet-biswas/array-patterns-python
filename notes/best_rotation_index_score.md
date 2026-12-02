# Find the left rotation scoring most values at or below their indices

Each value contributes a circular interval of rotations where its new index is too small. Add those bad intervals to a difference array, splitting wraparound intervals. The rotation with the fewest bad values has the largest score; scan in order for the earliest tie.

Complexity: O(n) time, O(n) space.

- [Implementation](../arrays/best_rotation_index_score.py)
- [Tests](../tests/test_best_rotation_index_score.py)

Run this exercise: `python -m unittest tests.test_best_rotation_index_score -v`
