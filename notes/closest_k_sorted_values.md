# Select the k closest values from a sorted array

The best k values form a contiguous sorted window, with smaller values winning equal-distance ties. Binary search its starting index by comparing the two values that distinguish neighboring windows. Sortedness is assumed.

Complexity: O(log(n + 1) + k) time, O(k) output space.

- [Implementation](../arrays/closest_k_sorted_values.py)
- [Tests](../tests/test_closest_k_sorted_values.py)

Run this exercise: `python -m unittest tests.test_closest_k_sorted_values -v`
