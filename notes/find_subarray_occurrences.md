# Find all occurrences of an array pattern with KMP

Build the pattern prefix-function, then use its failure links to avoid rescanning matched elements. After a full match, fall back to the longest border so overlapping occurrences remain visible. An empty pattern matches every boundary.

Complexity: O(n + m) time, O(m) auxiliary space plus output.

- [Implementation](../arrays/find_subarray_occurrences.py)
- [Tests](../tests/test_find_subarray_occurrences.py)

Run this exercise: `python -m unittest tests.test_find_subarray_occurrences -v`
