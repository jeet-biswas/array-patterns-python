# Create k strict interior peaks using minimum increments

A chosen peak must exceed its two original neighbors, costing max(0,max(neighbors)+1-value). Chosen peaks cannot be adjacent. Incrementing any unchosen value only makes constraints harder, so a nonadjacent-selection DP over these independent costs is optimal.

Complexity: O(n (k + 1)) time, O(n) space.

- [Implementation](../arrays/minimum_peak_increments.py)
- [Tests](../tests/test_minimum_peak_increments.py)

Run this exercise: `python -m unittest tests.test_minimum_peak_increments -v`
