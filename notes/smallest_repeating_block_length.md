# Find the shortest block that tiles an entire array

The longest proper border suggests a period n-border. It tiles the entire array only when it divides n; otherwise the whole array is the smallest block. The empty array has block length zero.

Complexity: O(n) time and space.

- [Implementation](../arrays/smallest_repeating_block_length.py)
- [Tests](../tests/test_smallest_repeating_block_length.py)

Run this exercise: `python -m unittest tests.test_smallest_repeating_block_length -v`
