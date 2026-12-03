# Minimize flips to make a binary array nondecreasing

Track the number of ones seen and the minimum flips for the processed prefix. A zero can either be flipped to one or kept after flipping all preceding ones. A one simply extends the ones count.

Complexity: O(n) time, O(1) space.

- [Implementation](../arrays/minimum_monotone_binary_flips.py)
- [Tests](../tests/test_minimum_monotone_binary_flips.py)

Run this exercise: `python -m unittest tests.test_minimum_monotone_binary_flips -v`
