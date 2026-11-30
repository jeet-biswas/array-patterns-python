# Count closed intervals covering each query position

An interval covers a query if it has started but has not ended strictly before the query. Sort start and end arrays separately; subtract the number of ends below the query from the number of starts at or below it. The different bound types preserve closed endpoints.

Complexity: O(n log n + q log(n + 1)) time, O(n + q) space.

- [Implementation](../arrays/closed_interval_coverage_counts.py)
- [Tests](../tests/test_closed_interval_coverage_counts.py)

Run this exercise: `python -m unittest tests.test_closed_interval_coverage_counts -v`
