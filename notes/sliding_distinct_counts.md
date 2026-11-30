# Count distinct values in each fixed-width window

Maintain frequencies in the active window. Remove zero-frequency keys when an element leaves so the dictionary size directly reports the distinct count. Each input element enters and leaves at most once.

Complexity: Expected O(n) time, O(min(n, k)) auxiliary space plus output.

- [Implementation](../arrays/sliding_distinct_counts.py)
- [Tests](../tests/test_sliding_distinct_counts.py)

Run this exercise: `python -m unittest tests.test_sliding_distinct_counts -v`
