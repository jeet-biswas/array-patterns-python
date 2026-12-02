# Find the largest square with an all-one border

Precompute downward and rightward one runs. At each top-left corner, try candidate sides from largest down, checking the far two edges in constant time. Interior cells may be zero. Return area rather than side length.

Complexity: O(r + r c min(r, c)) time, O(r c) space.

- [Implementation](../arrays/largest_one_bordered_square.py)
- [Tests](../tests/test_largest_one_bordered_square.py)

Run this exercise: `python -m unittest tests.test_largest_one_bordered_square -v`
