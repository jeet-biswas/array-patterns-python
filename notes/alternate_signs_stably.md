# Interleave nonnegative and negative values stably

Split into two stable queues, then take one from each queue until either is exhausted. Append the remainder in order. Zero belongs to the nonnegative queue; a flag chooses which queue starts.

Complexity: O(n) time and space.

- [Implementation](../arrays/alternate_signs_stably.py)
- [Tests](../tests/test_alternate_signs_stably.py)

Run this exercise: `python -m unittest tests.test_alternate_signs_stably -v`
