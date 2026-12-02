# Find the second strictly greater value to the right

Keep one stack waiting for a first greater element and another waiting for a second. Resolve second-waiting indices first, then transfer newly first-satisfied indices in reverse pop order to preserve the required stack ordering.

Complexity: O(n) time, O(n) space.

- [Implementation](../arrays/second_greater_right.py)
- [Tests](../tests/test_second_greater_right.py)

Run this exercise: `python -m unittest tests.test_second_greater_right -v`
