# Rotate each matrix perimeter ring

Enumerate each layer clockwise: top edge, right edge, reversed bottom edge, then reversed left edge. Move values forward by shift modulo the ring length. An inner row or column is its own ring; include each cell exactly once. Negative shifts move backwards.

Complexity: O(r + r c) time and space including output.

- [Implementation](../arrays/rotate_matrix_rings.py)
- [Tests](../tests/test_rotate_matrix_rings.py)

Run this exercise: `python -m unittest tests.test_rotate_matrix_rings -v`
