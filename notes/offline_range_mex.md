# Answer range minimum-excluded-value queries offline

Sort half-open queries by right endpoint. Maintain each candidate value's latest index in a segment tree storing interval minima. For range [l,r), a value is absent exactly when its latest index before r is below l. Descend to the first qualifying value. Candidates 0 through n suffice; negative and larger values are ignored.

Complexity: O((n + q) log(n + q + 2)) time, O(n + q) space.

- [Implementation](../arrays/offline_range_mex.py)
- [Tests](../tests/test_offline_range_mex.py)

Run this exercise: `python -m unittest tests.test_offline_range_mex -v`
