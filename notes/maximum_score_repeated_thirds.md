# Maximize score by repeatedly taking a value and replacing it by its ceiling third

Taking the largest available value is optimal because its future replacement is no larger than it and is monotone in it. A max heap exposes that choice each round. Add the removed value to the score, then return its ceiling third to the heap.

Complexity: O(n + k log(n + 1)) heap operations, O(n) space.

- [Implementation](../arrays/maximum_score_repeated_thirds.py)
- [Tests](../tests/test_maximum_score_repeated_thirds.py)

Run this exercise: `python -m unittest tests.test_maximum_score_repeated_thirds -v`
