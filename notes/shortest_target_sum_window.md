# Find the shortest exact-sum window with signed values

Store the latest index for each prefix sum. At a current prefix, the latest occurrence of prefix-target gives the shortest qualifying window ending here. Compare windows by length then starting index; query before recording the current prefix.

Complexity: O(n) expected time, O(n) space.

- [Implementation](../arrays/shortest_target_sum_window.py)
- [Tests](../tests/test_shortest_target_sum_window.py)

Run this exercise: `python -m unittest tests.test_shortest_target_sum_window -v`
