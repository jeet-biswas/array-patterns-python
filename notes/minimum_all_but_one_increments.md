# Equalize values by incrementing all but one per move

Adding one to all but one element is equivalent, up to a shared offset, to subtracting one from the omitted element. Thus each value must be lowered to the original minimum in this equivalent view. Summing those differences gives the minimum moves.

Complexity: O(n) time, O(1) space.

- [Implementation](../arrays/minimum_all_but_one_increments.py)
- [Tests](../tests/test_minimum_all_but_one_increments.py)

Run this exercise: `python -m unittest tests.test_minimum_all_but_one_increments -v`
