# Maximize two value differences plus an index distance

Expand the two value absolute differences into four sign choices while fixing the index sign. For each signed expression, its maximum minus minimum captures the best pair in either orientation. Global sign reversal covers the omitted index sign.

Complexity: O(n) time, O(1) auxiliary space.

- [Implementation](../arrays/maximum_absolute_pair_expression.py)
- [Tests](../tests/test_maximum_absolute_pair_expression.py)

Run this exercise: `python -m unittest tests.test_maximum_absolute_pair_expression -v`
