# Simulate repeated minimum-value multiplication with index ties

Store (value,index) pairs in a min heap so equal minima select the earliest original index. Replace the chosen pair after multiplication, and finally restore index order. This is an exact simulation; large integer costs grow with repeated multiplication.

Complexity: O(n + k log(n + 1)) heap operations, O(n) space.

- [Implementation](../arrays/repeated_minimum_multiplication.py)
- [Tests](../tests/test_repeated_minimum_multiplication.py)

Run this exercise: `python -m unittest tests.test_repeated_minimum_multiplication -v`
