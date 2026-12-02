# Choose a circular rotation maximizing mismatched positions

Evaluate each left rotation using modular indices, counting positions whose values differ from the original. Keep the first maximum to break ties by the smallest shift. This direct method supports repeated values, for which displacement alone does not imply mismatch.

Complexity: O(n squared) time, O(1) auxiliary space.

- [Implementation](../arrays/maximum_rotation_hamming_distance.py)
- [Tests](../tests/test_maximum_rotation_hamming_distance.py)

Run this exercise: `python -m unittest tests.test_maximum_rotation_hamming_distance -v`
