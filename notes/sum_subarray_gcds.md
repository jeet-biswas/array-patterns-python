# Sum the GCD of every contiguous subarray

Group ending windows by GCD and propagate each group through gcd(previous,value). Adjacent windows frequently collapse to the same divisor. R is the maximum number of distinct ending GCDs, bounded by O(1+log(M+1)) for maximum absolute value M. GCD cost depends on operand size.

Complexity: O(n R) expected map/GCD operations, O(R) states.

- [Implementation](../arrays/sum_subarray_gcds.py)
- [Tests](../tests/test_sum_subarray_gcds.py)

Run this exercise: `python -m unittest tests.test_sum_subarray_gcds -v`
