# Count all contiguous windows containing distinct values

Remember each value's last index and move the left boundary beyond a repeated occurrence when needed. Every suffix of the resulting distinct window is valid, so add its length at each right endpoint.

Complexity: Expected O(n) time, O(n) space.

- [Implementation](../arrays/count_duplicate_free_subarrays.py)
- [Tests](../tests/test_count_duplicate_free_subarrays.py)

Run this exercise: `python -m unittest tests.test_count_duplicate_free_subarrays -v`
