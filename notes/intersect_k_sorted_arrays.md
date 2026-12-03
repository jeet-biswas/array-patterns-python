# Find unique values shared by every sorted array

Choose a shortest row as the initial unique candidate list. Intersect it with each row using two pointers. The candidate list never grows, and every other row has at least the initial candidate length, bounding the total scans by N. m is the shortest-row length.

Complexity: O(k + N) time, O(m) auxiliary space plus output.

- [Implementation](../arrays/intersect_k_sorted_arrays.py)
- [Tests](../tests/test_intersect_k_sorted_arrays.py)

Run this exercise: `python -m unittest tests.test_intersect_k_sorted_arrays -v`
