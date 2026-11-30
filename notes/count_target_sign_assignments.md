# Count plus-or-minus sign assignments reaching a target

For each input index, branch every current total into plus and minus versions and accumulate multiplicities. Zero still has two distinct sign choices. R bounds reachable signed totals; exact counts may require large integers.

Complexity: Expected O(nR) time, O(R) space.

- [Implementation](../arrays/count_target_sign_assignments.py)
- [Tests](../tests/test_count_target_sign_assignments.py)

Run this exercise: `python -m unittest tests.test_count_target_sign_assignments -v`
