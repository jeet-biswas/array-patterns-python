# Merge many sorted arrays with a heap

Keep one candidate per nonempty row in a min-heap. Removing the smallest candidate reveals the next output value and makes room for its row successor. N is the total element count and k the number of rows. Rows may be empty; sortedness is assumed.

Complexity: O(k + N log(k + 1)) time, O(k) auxiliary space plus output.

- [Implementation](../arrays/merge_k_sorted_arrays.py)
- [Tests](../tests/test_merge_k_sorted_arrays.py)

Run this exercise: `python -m unittest tests.test_merge_k_sorted_arrays -v`
