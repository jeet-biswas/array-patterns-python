# Select a ranked value in every fixed-size window

Keep the active window in a sorted Python list, removing one occurrence of the outgoing value and inserting the incoming value with binary searches. Reading the rank is constant time; list insertion and deletion cost O(w), which is included in the bound.

Complexity: O(nw + w log w) time, O(w) auxiliary space plus output.

- [Implementation](../arrays/sliding_kth_smallest.py)
- [Tests](../tests/test_sliding_kth_smallest.py)

Run this exercise: `python -m unittest tests.test_sliding_kth_smallest -v`
