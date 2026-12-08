# Array patterns in Python

An array-only study collection: small implementations, explicit edge-case behavior,
complexity notes, and deterministic tests. Written with AI assistance and checked
against examples and independent reference approaches. No third-party packages.

## Run

Requires Python 3.10 or newer. From the repository root:

```sh
python -m unittest discover -s tests -v
```

Tests cover normal cases, boundaries, invalid inputs where specified, and
fixed-seed comparisons against simple reference solutions. This is learning code;
functions assume integer array elements. Sorted-input preconditions are documented
and deliberately not checked so logarithmic or constant-space bounds are retained.
Complexity uses the usual unit-cost arithmetic model unless a note says otherwise.

Functions document whether they mutate their input. `compact_sorted` returns the
length of a unique prefix; its remaining tail is unspecified. Range queries use
half-open intervals. See each implementation for its exact contract.

## Exercises

| # | Problem | Complexity | Notes |
|---|---|---|---|
| 1 | [Two sum](arrays/two_sum.py) | O(n) time, O(n) space | [Explanation](notes/two_sum.md) |
| 2 | [Maximum subarray sum](arrays/max_subarray.py) | O(n) time, O(1) space | [Explanation](notes/max_subarray.md) |
| 3 | [Rotate an array in place](arrays/rotate_right.py) | O(n) time, O(1) space | [Explanation](notes/rotate_right.md) |
| 4 | [Move zeros while preserving order](arrays/move_zeros.py) | O(n) time, O(1) space | [Explanation](notes/move_zeros.md) |
| 5 | [Remove duplicates from a sorted array](arrays/compact_sorted.py) | O(n) time, O(1) space | [Explanation](notes/compact_sorted.md) |
| 6 | [Merge two sorted arrays](arrays/merge_sorted.py) | O(n + m) time, O(n + m) output space | [Explanation](notes/merge_sorted.md) |
| 7 | [Product of all other elements](arrays/product_except_self.py) | O(n) arithmetic operations, O(n) output space | [Explanation](notes/product_except_self.md) |
| 8 | [Immutable prefix sums for range queries](arrays/prefix_range_sum.py) | O(n) build/space, O(1) per query | [Explanation](notes/prefix_range_sum.md) |
| 9 | [Verified majority element](arrays/majority_element.py) | O(n) time, O(1) space | [Explanation](notes/majority_element.md) |
| 10 | [Second largest distinct value](arrays/second_largest.py) | O(n) time, O(1) space | [Explanation](notes/second_largest.md) |
| 11 | [Strict leaders from the right](arrays/array_leaders.py) | O(n) time, O(n) output space | [Explanation](notes/array_leaders.md) |
| 12 | [Best single buy/sell profit](arrays/max_stock_profit.py) | O(n) time, O(1) space | [Explanation](notes/max_stock_profit.md) |
| 13 | [Trapping rain water](arrays/trap_rain_water.py) | O(n) time, O(1) space | [Explanation](notes/trap_rain_water.md) |
| 14 | [Longest consecutive value sequence](arrays/longest_consecutive.py) | Expected O(n) time, O(n) space | [Explanation](notes/longest_consecutive.md) |
| 15 | [Count subarrays with a target sum](arrays/count_subarrays_sum.py) | Expected O(n) time, O(n) space | [Explanation](notes/count_subarrays_sum.md) |
| 16 | [Sliding window maximum](arrays/sliding_window_max.py) | O(n) time, O(k) auxiliary space | [Explanation](notes/sliding_window_max.md) |
| 17 | [Sort an array containing 0, 1, and 2](arrays/sort_colors.py) | O(n) time, O(1) space | [Explanation](notes/sort_colors.md) |
| 18 | [Next lexicographic permutation](arrays/next_permutation.py) | O(n) time, O(1) space | [Explanation](notes/next_permutation.md) |
| 19 | [First occurrence binary search](arrays/binary_search.py) | O(log n) time, O(1) space | [Explanation](notes/binary_search.md) |
| 20 | [Container with most water](arrays/max_container_area.py) | O(n) time, O(1) space | [Explanation](notes/max_container_area.md) |
| 21 | [Sorted squares of a sorted array](arrays/sorted_squares.py) | O(n) time, O(n) output space | [Explanation](notes/sorted_squares.md) |
| 22 | [Unique zero-sum triplets](arrays/three_sum.py) | O(n squared) time, O(n) auxiliary space plus output | [Explanation](notes/three_sum.md) |
| 23 | [Maximum product subarray](arrays/max_product_subarray.py) | O(n) arithmetic operations, O(1) space | [Explanation](notes/max_product_subarray.md) |
| 24 | [Shortest subarray reaching a positive target](arrays/min_length_sum.py) | O(n) time, O(1) space | [Explanation](notes/min_length_sum.md) |
| 25 | [Longest subarray with an exact sum](arrays/longest_subarray_sum.py) | Expected O(n) time, O(n) space | [Explanation](notes/longest_subarray_sum.md) |
| 26 | [First equilibrium index](arrays/pivot_index.py) | O(n) time, O(1) space | [Explanation](notes/pivot_index.md) |
| 27 | [Multiset intersection of sorted arrays](arrays/intersect_sorted.py) | O(n + m) time, O(min(n, m)) output space | [Explanation](notes/intersect_sorted.md) |
| 28 | [Kth largest array element](arrays/kth_largest.py) | O(n log(k + 1)) time, O(k) space | [Explanation](notes/kth_largest.md) |
| 29 | [Merge overlapping closed intervals](arrays/merge_intervals.py) | O(n log n) time, O(n) space | [Explanation](notes/merge_intervals.md) |
| 30 | [Smallest missing positive integer](arrays/smallest_missing_positive.py) | O(n) time, O(1) space | [Explanation](notes/smallest_missing_positive.md) |
| 31 | [Maximum circular subarray sum](arrays/max_circular_subarray.py) | O(n) time, O(1) space | [Explanation](notes/max_circular_subarray.md) |
| 32 | [Sum of every subarray minimum](arrays/sum_subarray_minimums.py) | O(n) time, O(n) space | [Explanation](notes/sum_subarray_minimums.md) |
| 33 | [Minimum forward jumps to the last index](arrays/min_jumps.py) | O(n) time, O(1) space | [Explanation](notes/min_jumps.md) |
| 34 | [Count inversions using merge sort](arrays/inversion_count.py) | O(n log n) time, O(n) space | [Explanation](notes/inversion_count.md) |
| 35 | [Search a rotated sorted array](arrays/search_rotated.py) | O(log n) time, O(1) space | [Explanation](notes/search_rotated.md) |
| 36 | [Minimum arbitrary swaps to group ones](arrays/min_swaps_group_ones.py) | O(n) time, O(1) space | [Explanation](notes/min_swaps_group_ones.md) |
| 37 | [Unique quadruplets with a target sum](arrays/four_sum.py) | O(n cubed) time, O(n) auxiliary space plus output | [Explanation](notes/four_sum.md) |
| 38 | [Closest triplet sum with deterministic ties](arrays/three_sum_closest.py) | O(n squared) time, O(n) space | [Explanation](notes/three_sum_closest.md) |
| 39 | [Maximum sum of nonadjacent elements](arrays/max_non_adjacent_sum.py) | O(n) time, O(1) space | [Explanation](notes/max_non_adjacent_sum.md) |
| 40 | [Length of a strictly increasing subsequence](arrays/lis_length.py) | O(n log(n + 1)) time, O(n) space | [Explanation](notes/lis_length.md) |
| 41 | [Count smaller elements to the right](arrays/count_smaller_right.py) | O(n log(n + 1)) time, O(n) space | [Explanation](notes/count_smaller_right.md) |
| 42 | [Next strictly greater element on the right](arrays/next_greater_right.py) | O(n) time, O(n) space | [Explanation](notes/next_greater_right.md) |
| 43 | [Days until a warmer temperature](arrays/daily_temperatures.py) | O(n) time, O(n) space | [Explanation](notes/daily_temperatures.md) |
| 44 | [Largest rectangle in a histogram](arrays/largest_histogram_rectangle.py) | O(n) time, O(n) space | [Explanation](notes/largest_histogram_rectangle.md) |
| 45 | [Maximum width ramp](arrays/max_width_ramp.py) | O(n) time, O(n) space | [Explanation](notes/max_width_ramp.md) |
| 46 | [Shortest window that needs sorting](arrays/shortest_unsorted_window.py) | O(n) time, O(1) space | [Explanation](notes/shortest_unsorted_window.md) |
| 47 | [Count subarrays divisible by a modulus](arrays/count_subarrays_divisible.py) | Expected O(n) time, O(min(n, k)) space | [Explanation](notes/count_subarrays_divisible.md) |
| 48 | [Longest subarray with equal zeros and ones](arrays/longest_balanced_binary.py) | Expected O(n) time, O(n) space | [Explanation](notes/longest_balanced_binary.md) |
| 49 | [Longest ones window after limited flips](arrays/longest_ones_after_flips.py) | O(n) time, O(1) space | [Explanation](notes/longest_ones_after_flips.md) |
| 50 | [Count subarrays with exactly k distinct values](arrays/subarrays_exactly_k_distinct.py) | Expected O(n) time, O(min(n, k)) space | [Explanation](notes/subarrays_exactly_k_distinct.md) |
| 51 | [Shortest qualifying subarray with signed values](arrays/shortest_subarray_signed.py) | O(n) time, O(n) space | [Explanation](notes/shortest_subarray_signed.md) |
| 52 | [Median of two sorted arrays](arrays/median_two_sorted.py) | O(log(min(n, m) + 1)) time, O(1) space | [Explanation](notes/median_two_sorted.md) |
| 53 | [Kth missing positive integer in a sorted array](arrays/kth_missing_positive.py) | O(log(n + 1)) time, O(1) space | [Explanation](notes/kth_missing_positive.md) |
| 54 | [Best sum of two fixed-length disjoint subarrays](arrays/max_sum_two_nonoverlapping.py) | O(n) time, O(n) space | [Explanation](notes/max_sum_two_nonoverlapping.md) |
| 55 | [Apply many range increments with a difference array](arrays/range_additions.py) | O(n + q) time, O(n) space | [Explanation](notes/range_additions.md) |
| 56 | [Best pair score with a distance penalty](arrays/best_sightseeing_pair.py) | O(n) time, O(1) space | [Explanation](notes/best_sightseeing_pair.md) |
| 57 | [Lower and upper bounds in a sorted array](arrays/equal_range.py) | O(log(n + 1)) time, O(1) space | [Explanation](notes/equal_range.md) |
| 58 | [Minimum in a rotated array with duplicates](arrays/find_min_rotated.py) | O(log n) typical, O(n) worst-case time, O(1) space | [Explanation](notes/find_min_rotated.md) |
| 59 | [Find a strict local peak](arrays/peak_index.py) | O(log(n + 1)) time, O(1) space | [Explanation](notes/peak_index.md) |
| 60 | [Duplicate zeros in a fixed-length array](arrays/duplicate_zeros.py) | O(n) time, O(1) space | [Explanation](notes/duplicate_zeros.md) |
| 61 | [Merge sorted arrays into an existing buffer](arrays/merge_into_buffer.py) | O(n + m) time, O(1) space | [Explanation](notes/merge_into_buffer.md) |
| 62 | [Increment a decimal digit array](arrays/plus_one.py) | O(n) time, O(n) output space | [Explanation](notes/plus_one.md) |
| 63 | [Add two decimal digit arrays](arrays/add_digit_arrays.py) | O(n + m) time, O(max(n, m)) output space | [Explanation](notes/add_digit_arrays.md) |
| 64 | [Generate one row of Pascal triangle](arrays/pascal_row.py) | O(n squared) arithmetic operations, O(n) space | [Explanation](notes/pascal_row.md) |
| 65 | [Longest strict mountain subarray](arrays/longest_mountain.py) | O(n) time, O(1) space | [Explanation](notes/longest_mountain.md) |
| 66 | [Smallest ordered prefix-suffix partition](arrays/partition_disjoint.py) | O(n) time, O(1) space | [Explanation](notes/partition_disjoint.md) |
| 67 | [Maximum independently sortable chunks](arrays/max_chunks_sorted.py) | O(n) time, O(n) space | [Explanation](notes/max_chunks_sorted.md) |
| 68 | [Minimum increments to make values unique](arrays/min_increment_unique.py) | O(n log n) time, O(n) space | [Explanation](notes/min_increment_unique.md) |
| 69 | [Minimum unit moves to equalize an array](arrays/min_moves_equal.py) | O(n log n) time, O(n) space | [Explanation](notes/min_moves_equal.md) |
| 70 | [Maximum absolute subarray sum](arrays/max_absolute_subarray.py) | O(n) time, O(1) space | [Explanation](notes/max_absolute_subarray.md) |
| 71 | [Maximum sum strictly increasing subsequence](arrays/max_sum_increasing_subsequence.py) | O(n squared) time, O(n) space | [Explanation](notes/max_sum_increasing_subsequence.md) |
| 72 | [Count longest increasing subsequences](arrays/count_lis.py) | O(n squared) time, O(n) space | [Explanation](notes/count_lis.md) |
| 73 | [Longest arithmetic subsequence](arrays/longest_arithmetic_subsequence.py) | Expected O(n squared) time, O(n squared) space | [Explanation](notes/longest_arithmetic_subsequence.md) |
| 74 | [Count contiguous arithmetic slices](arrays/arithmetic_slices.py) | O(n) time, O(1) space | [Explanation](notes/arithmetic_slices.md) |
| 75 | [Maximum subset sum divisible by three](arrays/max_sum_divisible_three.py) | O(n) time, O(1) space | [Explanation](notes/max_sum_divisible_three.md) |
| 76 | [Minimize the largest contiguous partition sum](arrays/split_array_min_largest_sum.py) | O(n log(S + 1)) time, O(1) space | [Explanation](notes/split_array_min_largest_sum.md) |
| 77 | [Maximize minimum distance between selected positions](arrays/max_min_distance.py) | O(n log n + n log(D + 1)) time, O(n) space | [Explanation](notes/max_min_distance.md) |
| 78 | [Partition an array into equal-sum subsets](arrays/can_partition_equal_subset.py) | O(nT) time, O(T) space | [Explanation](notes/can_partition_equal_subset.md) |
| 79 | [Count subsets with a target sum](arrays/subset_sum_count.py) | Expected O(nR) time, O(R) space | [Explanation](notes/subset_sum_count.md) |
| 80 | [Maximum subarray sum with at most one deletion](arrays/max_subarray_one_deletion.py) | O(n) time, O(1) space | [Explanation](notes/max_subarray_one_deletion.md) |
| 81 | [Maximum stock profit with a one-day cooldown](arrays/max_profit_cooldown.py) | O(n) time, O(1) space | [Explanation](notes/max_profit_cooldown.md) |
| 82 | [Count pairs with a greater-than-double relation](arrays/count_reverse_pairs.py) | O(n log n) time, O(n) space | [Explanation](notes/count_reverse_pairs.md) |
| 83 | [Count valid triangle triplets](arrays/triangle_count.py) | O(n squared) time, O(n) space | [Explanation](notes/triangle_count.md) |
| 84 | [Count subarrays with product below a threshold](arrays/count_product_below.py) | O(n) arithmetic operations, O(1) space | [Explanation](notes/count_product_below.md) |
| 85 | [Count subarrays with maximum in an interval](arrays/count_bounded_max.py) | O(n) time, O(1) space | [Explanation](notes/count_bounded_max.md) |
| 86 | [Count subarrays with exact minimum and maximum](arrays/count_fixed_bounds.py) | O(n) time, O(1) space | [Explanation](notes/count_fixed_bounds.md) |
| 87 | [Maximum frequency after limited increments](arrays/max_frequency_increments.py) | O(n log n) time, O(n) space | [Explanation](notes/max_frequency_increments.md) |
| 88 | [Shortest removal making the remaining sum divisible](arrays/min_removal_divisible.py) | Expected O(n) time, O(min(n, p)) space | [Explanation](notes/min_removal_divisible.md) |
| 89 | [Minimum end removals with a target sum](arrays/min_end_removals_sum.py) | Expected O(n) time, O(n) space | [Explanation](notes/min_end_removals_sum.md) |
| 90 | [Minimum arbitrary swaps to sort a permutation](arrays/min_swaps_permutation.py) | O(n) time, O(n) space | [Explanation](notes/min_swaps_permutation.md) |
| 91 | [Maximum index-weighted rotation score](arrays/max_rotation_score.py) | O(n) time, O(1) space | [Explanation](notes/max_rotation_score.md) |
| 92 | [Next greater values in a circular array](arrays/circular_next_greater.py) | O(n) time, O(n) space | [Explanation](notes/circular_next_greater.md) |
| 93 | [Resolve one-dimensional asteroid collisions](arrays/asteroid_collision.py) | O(n) time, O(n) space | [Explanation](notes/asteroid_collision.md) |
| 94 | [Apply the first eligible future price discount](arrays/final_discount_prices.py) | O(n) time, O(n) space | [Explanation](notes/final_discount_prices.md) |
| 95 | [Compute consecutive backward stock spans](arrays/stock_spans.py) | O(n) time, O(n) space | [Explanation](notes/stock_spans.md) |
| 96 | [Sum of all contiguous subarray ranges](arrays/sum_subarray_ranges.py) | O(n) time, O(n) space | [Explanation](notes/sum_subarray_ranges.md) |
| 97 | [Maximum subarray sum with a divisible length](arrays/max_sum_length_multiple.py) | Expected O(n) time, O(min(n, k)) space | [Explanation](notes/max_sum_length_multiple.md) |
| 98 | [Minimum adjacent swaps to group all ones](arrays/min_adjacent_swaps_ones.py) | O(n) time, O(n) space | [Explanation](notes/min_adjacent_swaps_ones.md) |
| 99 | [Minimum candies respecting adjacent ratings](arrays/minimum_candy.py) | O(n) time, O(n) space | [Explanation](notes/minimum_candy.md) |
| 100 | [Find a feasible circular gas-station start](arrays/gas_station_start.py) | O(n) time, O(1) space | [Explanation](notes/gas_station_start.md) |
| 101 | [Longest alternating-difference subsequence](arrays/wiggle_subsequence_length.py) | O(n) time, O(1) space | [Explanation](notes/wiggle_subsequence_length.md) |
| 102 | [Longest window with bounded value spread](arrays/longest_subarray_limit.py) | O(n) time, O(n) space | [Explanation](notes/longest_subarray_limit.md) |
| 103 | [Medians of consecutive fixed-size windows](arrays/sliding_window_medians.py) | O(nk + k log k) time, O(k) auxiliary space | [Explanation](notes/sliding_window_medians.md) |
| 104 | [Count subarray sums inside an inclusive range](arrays/count_range_sums.py) | O(n log n) time, O(n) space | [Explanation](notes/count_range_sums.md) |
| 105 | [Count subarrays with a target XOR](arrays/count_subarrays_xor.py) | Expected O(n) time, O(n) space | [Explanation](notes/count_subarrays_xor.md) |
| 106 | [Maximum XOR of two array elements](arrays/max_xor_pair.py) | O(nB) time, O(nB) space | [Explanation](notes/max_xor_pair.md) |
| 107 | [Static half-open range XOR queries](arrays/xor_range_query.py) | O(n) build/space, O(1) query operations | [Explanation](notes/xor_range_query.md) |
| 108 | [Shortest subarray meeting a bitwise OR threshold](arrays/shortest_subarray_or.py) | O(nB) time, O(B) auxiliary space | [Explanation](notes/shortest_subarray_or.md) |
| 109 | [Count distinct OR results of all subarrays](arrays/count_distinct_subarray_ors.py) | Expected O(nB) set operations, O(nB) space | [Explanation](notes/count_distinct_subarray_ors.md) |
| 110 | [Maximum bitwise AND of two elements](arrays/max_and_pair.py) | O(nB) bit checks, O(1) auxiliary slots | [Explanation](notes/max_and_pair.md) |
| 111 | [Count splits with equal left and right XOR](arrays/count_equal_xor_triplets.py) | Expected O(n) hash operations, O(n) space | [Explanation](notes/count_equal_xor_triplets.md) |
| 112 | [Sum of all odd-length subarrays](arrays/sum_odd_length_subarrays.py) | O(n) time, O(1) space | [Explanation](notes/sum_odd_length_subarrays.md) |
| 113 | [Range sums with position-relative weights](arrays/weighted_range_sum.py) | O(n) build/space, O(1) per query | [Explanation](notes/weighted_range_sum.md) |
| 114 | [Static range minimum sparse table](arrays/range_min_table.py) | O(n log(n + 1)) build/space, O(1) queries | [Explanation](notes/range_min_table.md) |
| 115 | [Mutable range sums with a Fenwick array](arrays/fenwick_range_sum.py) | O(n) build/space, O(log(n + 1)) updates and queries | [Explanation](notes/fenwick_range_sum.md) |
| 116 | [Batch distinct-value counts for array ranges](arrays/offline_distinct_queries.py) | Expected O((n + q) log(n + 2)) time, O(n + q) space | [Explanation](notes/offline_distinct_queries.md) |
| 117 | [Kth smallest absolute pair distance](arrays/kth_pair_distance.py) | O(n log n + n log(D + 1)) time, O(n) space | [Explanation](notes/kth_pair_distance.md) |
| 118 | [Enumerate the smallest pairs from two sorted arrays](arrays/smallest_pair_sums.py) | O(r + t log(r + 1)) time, O(r) space plus output | [Explanation](notes/smallest_pair_sums.md) |
| 119 | [Equalize array values with per-element costs](arrays/min_cost_equal_weighted.py) | O(n log n) time, O(n) space | [Explanation](notes/min_cost_equal_weighted.md) |
| 120 | [Maximum score from exactly k end picks](arrays/max_points_from_ends.py) | O(k) time, O(1) space | [Explanation](notes/max_points_from_ends.md) |
| 121 | [Minimum splits to make an array nondecreasing](arrays/minimum_replacements_sorted.py) | O(n) arithmetic operations, O(1) space | [Explanation](notes/minimum_replacements_sorted.md) |
| 122 | [Median after each array prefix](arrays/running_medians.py) | O(n log(n + 1)) time, O(n) space | [Explanation](notes/running_medians.md) |
| 123 | [Best three disjoint fixed-length windows](arrays/max_sum_three_windows.py) | O(n) time, O(n) space | [Explanation](notes/max_sum_three_windows.md) |
| 124 | [Maximum sum of exactly k equal-width windows](arrays/max_sum_k_windows.py) | O(nk) time, O(n) space | [Explanation](notes/max_sum_k_windows.md) |
| 125 | [Stock profit with a transaction limit](arrays/max_profit_transactions.py) | O(n min(k, n)) time, O(min(k, n)) space | [Explanation](notes/max_profit_transactions.md) |
| 126 | [Stock profit with a fee per completed trade](arrays/max_profit_fee.py) | O(n) time, O(1) space | [Explanation](notes/max_profit_fee.md) |
| 127 | [Longest alternating contiguous comparison run](arrays/longest_turbulent_subarray.py) | O(n) time, O(1) space | [Explanation](notes/longest_turbulent_subarray.md) |
| 128 | [Count contiguous subarrays with odd sum](arrays/count_odd_sum_subarrays.py) | O(n) time, O(1) space | [Explanation](notes/count_odd_sum_subarrays.md) |
| 129 | [Count equal-value index pairs](arrays/count_equal_pairs.py) | Expected O(n) time, O(n) space | [Explanation](notes/count_equal_pairs.md) |
| 130 | [Count pairs violating the index-value difference rule](arrays/count_bad_pairs.py) | Expected O(n) time, O(n) space | [Explanation](notes/count_bad_pairs.md) |
| 131 | [Count index pairs with a fixed absolute difference](arrays/count_pairs_difference.py) | Expected O(n) time, O(n) space | [Explanation](notes/count_pairs_difference.md) |
| 132 | [Count all index pairs with a target sum](arrays/count_pair_sums.py) | Expected O(n) time, O(n) space | [Explanation](notes/count_pair_sums.md) |
| 133 | [Count pairs below a strict sum threshold](arrays/count_pairs_below_sum.py) | O(n log n) time, O(n) space | [Explanation](notes/count_pairs_below_sum.md) |
| 134 | [Count subsequences with bounded minimum-plus-maximum](arrays/count_subsequences_minmax.py) | O(n log n) comparisons, O(n) auxiliary slots | [Explanation](notes/count_subsequences_minmax.md) |
| 135 | [Sum widths of all nonempty subsequences](arrays/sum_subsequence_widths.py) | O(n log n) comparisons, O(n) auxiliary slots | [Explanation](notes/sum_subsequence_widths.md) |
| 136 | [Choose paired indices for maximum sum-times-minimum](arrays/max_subsequence_score.py) | O(n log n + n log(k + 1)) time, O(n + k) space | [Explanation](notes/max_subsequence_score.md) |
| 137 | [Minimum time for parallel workers to finish trips](arrays/min_total_trip_time.py) | O(n log(T + 1)) time, O(1) space | [Explanation](notes/min_total_trip_time.md) |
| 138 | [Earliest day for disjoint adjacent bouquets](arrays/min_bouquet_day.py) | O(n log(D + 1)) time, O(1) space | [Explanation](notes/min_bouquet_day.md) |
| 139 | [Count products meeting a threshold for each query value](arrays/successful_product_pairs.py) | O(m log m + n log(m + 1)) time, O(n + m) space | [Explanation](notes/successful_product_pairs.md) |
| 140 | [Minimize paired absolute differences with one replacement](arrays/min_absolute_sum_difference.py) | O(n log n) time, O(n) space | [Explanation](notes/min_absolute_sum_difference.md) |
| 141 | [Minimum range after at most three value changes](arrays/minimum_range_three_changes.py) | O(n log n) time, O(n) space | [Explanation](notes/minimum_range_three_changes.md) |
| 142 | [Count all-zero contiguous subarrays](arrays/zero_filled_subarrays.py) | O(n) time, O(1) space | [Explanation](notes/zero_filled_subarrays.md) |
| 143 | [Longest subarray with positive product](arrays/longest_positive_product.py) | O(n) time, O(1) space | [Explanation](notes/longest_positive_product.md) |
| 144 | [Maximum alternating signed subsequence sum](arrays/max_alternating_subsequence_sum.py) | O(n) time, O(1) space | [Explanation](notes/max_alternating_subsequence_sum.md) |
| 145 | [Best sum after replacing blocks by their maxima](arrays/partition_max_sum.py) | O(nk) time, O(n) space | [Explanation](notes/partition_max_sum.md) |
| 146 | [Maximum score when adjacent values are forbidden](arrays/delete_and_earn.py) | O(n + u log u) time, O(u) space | [Explanation](notes/delete_and_earn.md) |
| 147 | [Maximum nonadjacent sum on a circular array](arrays/max_circular_nonadjacent_sum.py) | O(n) time, O(1) auxiliary space | [Explanation](notes/max_circular_nonadjacent_sum.md) |
| 148 | [Minimum cost to climb an array of steps](arrays/min_climbing_cost.py) | O(n) time, O(1) space | [Explanation](notes/min_climbing_cost.md) |
| 149 | [Maximum score with bounded forward jumps](arrays/max_jump_score.py) | O(n) time, O(n) space | [Explanation](notes/max_jump_score.md) |
| 150 | [Maximum subsequence sum with bounded index gaps](arrays/constrained_subsequence_sum.py) | O(n) time, O(min(n, k)) auxiliary space | [Explanation](notes/constrained_subsequence_sum.md) |
| 151 | [Shortest contiguous removal leaving a sorted array](arrays/shortest_removal_sorted.py) | O(n) time, O(1) space | [Explanation](notes/shortest_removal_sorted.md) |
| 152 | [Maximum subarray sum times its minimum](arrays/max_subarray_min_product.py) | O(n) time, O(n) space | [Explanation](notes/max_subarray_min_product.md) |
| 153 | [Largest minimum-times-length score containing an index](arrays/max_score_containing_index.py) | O(n) time, O(n) space | [Explanation](notes/max_score_containing_index.md) |
| 154 | [Count subarrays containing enough equal-value pairs](arrays/count_subarrays_pair_threshold.py) | Expected O(n) time, O(n) space | [Explanation](notes/count_subarrays_pair_threshold.md) |
| 155 | [Count windows containing every distinct array value](arrays/count_complete_subarrays.py) | Expected O(n) time, O(n) space | [Explanation](notes/count_complete_subarrays.md) |
| 156 | [Count all windows with a bounded value spread](arrays/count_bounded_spread_subarrays.py) | O(n) time, O(n) space | [Explanation](notes/count_bounded_spread_subarrays.md) |
| 157 | [Count strictly increasing contiguous subarrays](arrays/count_increasing_subarrays.py) | O(n) time, O(1) space | [Explanation](notes/count_increasing_subarrays.md) |
| 158 | [Count contiguous alternating binary windows](arrays/count_alternating_binary_subarrays.py) | O(n) time, O(1) space | [Explanation](notes/count_alternating_binary_subarrays.md) |
| 159 | [Longest subsequence with a specified difference](arrays/longest_fixed_difference_subsequence.py) | Expected O(n) time, O(n) space | [Explanation](notes/longest_fixed_difference_subsequence.md) |
| 160 | [Count arithmetic subsequences of length at least three](arrays/count_arithmetic_subsequences.py) | Expected O(n squared) time, O(n squared) space | [Explanation](notes/count_arithmetic_subsequences.md) |
| 161 | [Maximum dot product of two nonempty subsequences](arrays/max_subsequence_dot_product.py) | O(nm) time, O(m) space | [Explanation](notes/max_subsequence_dot_product.md) |
| 162 | [Maximum ordered equal-value matches between arrays](arrays/max_uncrossed_matches.py) | O(nm) time, O(m) space | [Explanation](notes/max_uncrossed_matches.md) |
| 163 | [Longest contiguous block shared by two arrays](arrays/longest_common_subarray.py) | O(nm) time, O(m) space | [Explanation](notes/longest_common_subarray.md) |
| 164 | [Insert the fewest values to embed a distinct target](arrays/min_insertions_target_subsequence.py) | O(n + m log(n + 1)) time, O(n) space | [Explanation](notes/min_insertions_target_subsequence.md) |
| 165 | [Fewest replacements to obtain consecutive distinct values](arrays/min_replacements_continuous.py) | O(n log n) time, O(n) space | [Explanation](notes/min_replacements_continuous.md) |
| 166 | [Recover a nonnegative array from shuffled values and doubles](arrays/recover_doubled_array.py) | O(n log n) time, O(n) space | [Explanation](notes/recover_doubled_array.md) |
| 167 | [Pair a signed array into value-and-double pairs](arrays/can_pair_doubles.py) | O(n + u log u) time, O(u) space | [Explanation](notes/can_pair_doubles.md) |
| 168 | [Check whether every inversion is between neighbors](arrays/only_local_inversions.py) | O(n) time, O(1) space | [Explanation](notes/only_local_inversions.md) |
| 169 | [Detect a strict 132 pattern in an array](arrays/has_132_pattern.py) | O(n) time, O(n) space | [Explanation](notes/has_132_pattern.md) |
| 170 | [Validate paired push and pop arrays](arrays/valid_stack_sequences.py) | O(n) time, O(n) space | [Explanation](notes/valid_stack_sequences.md) |
| 171 | [Count visible people to the right by height](arrays/visible_people_right.py) | O(n) time, O(n) space | [Explanation](notes/visible_people_right.md) |
| 172 | [Fewest points needed to hit all closed intervals](arrays/minimum_interval_arrows.py) | O(n log n) time, O(n) space | [Explanation](notes/minimum_interval_arrows.md) |
| 173 | [Fewest removals to make half-open intervals disjoint](arrays/minimum_interval_removals.py) | O(n log n) time, O(n) space | [Explanation](notes/minimum_interval_removals.md) |
| 174 | [Intersect two sorted disjoint interval arrays](arrays/intersect_interval_arrays.py) | O(n + m) time, O(n + m) output space | [Explanation](notes/intersect_interval_arrays.md) |
| 175 | [Insert and merge one closed interval into a sorted array](arrays/insert_closed_interval.py) | O(n) time, O(n) output space | [Explanation](notes/insert_closed_interval.md) |
| 176 | [Attend the most events with one event per integer day](arrays/max_attendable_events.py) | O(n log n) time, O(n) space | [Explanation](notes/max_attendable_events.md) |
| 177 | [Check vehicle capacity across trip intervals](arrays/car_pooling_feasible.py) | O(n log n) time, O(n) space | [Explanation](notes/car_pooling_feasible.md) |
| 178 | [Minimum scheduling slots for repeated tasks with cooldown](arrays/least_task_intervals.py) | Expected O(n) time, O(u) space | [Explanation](notes/least_task_intervals.md) |
| 179 | [Fewest distinct values after exactly k deletions](arrays/least_unique_after_removals.py) | O(n + u log u) time, O(u) space | [Explanation](notes/least_unique_after_removals.md) |
| 180 | [Select and order values for the largest time-weighted sum](arrays/max_time_weighted_satisfaction.py) | O(n log n) time, O(n) space | [Explanation](notes/max_time_weighted_satisfaction.md) |
| 181 | [Fewest patches to cover every subset sum up to a target](arrays/minimum_coverage_patches.py) | O(n + log(target + 1)) time, O(1) auxiliary space | [Explanation](notes/minimum_coverage_patches.md) |
| 182 | [Fewest fixed-length bit flips to obtain all ones](arrays/minimum_k_bit_flips.py) | O(n) time, O(n) space | [Explanation](notes/minimum_k_bit_flips.md) |
| 183 | [Longest window whose elements share no set bits](arrays/longest_disjoint_bit_window.py) | O(n) bitwise operations, O(1) auxiliary slots | [Explanation](notes/longest_disjoint_bit_window.md) |
| 184 | [Largest sum of a fixed-size window with distinct values](arrays/max_distinct_window_sum.py) | Expected O(n) time, O(min(n, k)) space | [Explanation](notes/max_distinct_window_sum.md) |
| 185 | [Largest sum of a duplicate-free contiguous window](arrays/max_unique_subarray_sum.py) | Expected O(n) time, O(n) space | [Explanation](notes/max_unique_subarray_sum.md) |
| 186 | [Count subarrays containing the global maximum at least k times](arrays/count_global_max_occurrences.py) | O(n) time, O(1) space | [Explanation](notes/count_global_max_occurrences.md) |
| 187 | [Longest equal-value block after limited deletions](arrays/longest_equal_after_deletions.py) | Expected O(n) time, O(n) space | [Explanation](notes/longest_equal_after_deletions.md) |
| 188 | [Fewest arbitrary swaps to group ones around a circle](arrays/min_circular_swaps_group_ones.py) | O(n) time, O(1) space | [Explanation](notes/min_circular_swaps_group_ones.md) |
| 189 | [Kth smallest sum among all nonempty subarrays](arrays/kth_smallest_subarray_sum.py) | O(n log(S + 1)) time, O(1) space | [Explanation](notes/kth_smallest_subarray_sum.md) |
| 190 | [Maximum subarray sum with length inside a range](arrays/max_sum_length_range.py) | O(n) time, O(n) space | [Explanation](notes/max_sum_length_range.md) |
| 191 | [Count subarrays with a specified greatest common divisor](arrays/count_subarray_gcd.py) | O(n log(M + 1)) GCD operations, O(log(M + 1)) states | [Explanation](notes/count_subarray_gcd.md) |
| 192 | [Count subarrays with a specified least common multiple](arrays/count_subarray_lcm.py) | O(n log(target + 1)) LCM operations, O(log(target + 1)) states | [Explanation](notes/count_subarray_lcm.md) |
| 193 | [Recover a largest pairwise-divisible subset](arrays/largest_divisible_subset.py) | O(n squared) time, O(n) space | [Explanation](notes/largest_divisible_subset.md) |
| 194 | [Pair all elements so each pair sum is divisible](arrays/can_pair_divisible_sums.py) | Expected O(n) time, O(min(n, modulus)) space | [Explanation](notes/can_pair_divisible_sums.md) |
| 195 | [Fewest deletions to form a strict mountain subsequence](arrays/minimum_mountain_removals.py) | O(n log(n + 1)) time, O(n) space | [Explanation](notes/minimum_mountain_removals.md) |
| 196 | [Longest subsequence with an exact signed sum](arrays/longest_subsequence_target_sum.py) | Expected O(nR) time, O(R) space | [Explanation](notes/longest_subsequence_target_sum.md) |
| 197 | [Maximum value from at most k nonoverlapping events](arrays/max_value_k_events.py) | O(n log n + nk) time, O(n) space | [Explanation](notes/max_value_k_events.md) |
| 198 | [Fewest fuel stops needed to reach a destination](arrays/minimum_refuel_stops.py) | O(n log(n + 1)) time, O(n) space | [Explanation](notes/minimum_refuel_stops.md) |
| 199 | [Furthest array position reachable with bricks and ladders](arrays/furthest_reachable_building.py) | O(n log(min(n, L) + 2)) time, O(min(n, L) + 1) space | [Explanation](notes/furthest_reachable_building.md) |
| 200 | [Hire from both array ends with a limited candidate pool](arrays/total_hiring_cost.py) | O(n + (c + k) log(c + 1)) time, O(c) space | [Explanation](notes/total_hiring_cost.md) |
| 201 | [Minimum total cost of merging array weights in pairs](arrays/minimum_merge_cost.py) | O(n log(n + 1)) time, O(n) space | [Explanation](notes/minimum_merge_cost.md) |
| 202 | [Maximize capital by selecting affordable projects](arrays/maximize_project_capital.py) | O(n log n + k log(n + 1)) time, O(n) space | [Explanation](notes/maximize_project_capital.md) |
| 203 | [Sum absolute differences from each sorted array value](arrays/sum_absolute_differences_sorted.py) | O(n) time, O(n) output space | [Explanation](notes/sum_absolute_differences_sorted.md) |
| 204 | [Sum distances to matching values at every index](arrays/equal_value_index_distances.py) | Expected O(n) time, O(n) space | [Explanation](notes/equal_value_index_distances.md) |
| 205 | [Count subarray deletions leaving a strictly increasing array](arrays/count_increasing_remainder_removals.py) | O(n) time, O(1) space | [Explanation](notes/count_increasing_remainder_removals.md) |
| 206 | [Minimum cutting cost for an array of cut positions](arrays/minimum_stick_cut_cost.py) | O(m cubed) time, O(m squared) space | [Explanation](notes/minimum_stick_cut_cost.md) |
| 207 | [Longest chain of strictly separated interval pairs](arrays/longest_interval_chain.py) | O(n log n) time, O(n) space | [Explanation](notes/longest_interval_chain.md) |
| 208 | [Minimum resources for overlapping half-open intervals](arrays/minimum_parallel_resources.py) | O(n log n) time, O(n) space | [Explanation](notes/minimum_parallel_resources.md) |
| 209 | [Most equal values after bounded independent adjustments](arrays/max_equal_after_adjustments.py) | O(n log n) time, O(n) space | [Explanation](notes/max_equal_after_adjustments.md) |
| 210 | [Minimize the largest difference among disjoint pairs](arrays/minimize_max_pair_difference.py) | O(n log n + n log(D + 1)) time, O(n) space | [Explanation](notes/minimize_max_pair_difference.md) |
| 211 | [Minimize the largest value by transferring units left](arrays/minimize_max_after_left_moves.py) | O(n) time, O(1) space | [Explanation](notes/minimize_max_after_left_moves.md) |
| 212 | [Fastest synchronous neighbor copying on a circular array](arrays/minimum_circular_equalization_seconds.py) | Expected O(n) time, O(n) space | [Explanation](notes/minimum_circular_equalization_seconds.md) |
| 213 | [Fewest adjacent swaps to alternate a binary array](arrays/min_adjacent_swaps_alternating.py) | O(n) time, O(n) space | [Explanation](notes/min_adjacent_swaps_alternating.md) |
| 214 | [Fewest decrements to make alternating strict valleys](arrays/minimum_decrements_zigzag.py) | O(n) time, O(1) space | [Explanation](notes/minimum_decrements_zigzag.md) |
| 215 | [Count strictly increasing or decreasing index triplets](arrays/count_monotone_triplets.py) | O(n squared) time, O(1) auxiliary space | [Explanation](notes/count_monotone_triplets.md) |
| 216 | [Count index quadruplets with a target sum](arrays/count_target_quadruplets.py) | Expected O(n squared) time, O(n squared) space | [Explanation](notes/count_target_quadruplets.md) |
| 217 | [Count target-sum choices from four separate arrays](arrays/four_array_sum_count.py) | Expected O(ab + cd) time, O(ab) space | [Explanation](notes/four_array_sum_count.md) |
| 218 | [Count ordered four-index tuples with equal pair products](arrays/count_equal_product_tuples.py) | Expected O(n squared) time, O(n squared) space | [Explanation](notes/count_equal_product_tuples.md) |
| 219 | [Longest interval with a strict majority above a threshold](arrays/longest_majority_above_threshold.py) | O(n) time, O(n) space | [Explanation](notes/longest_majority_above_threshold.md) |
| 220 | [Partition ordered jobs into days with minimum difficulty](arrays/minimum_job_schedule_difficulty.py) | O(dn squared) time, O(n) space | [Explanation](notes/minimum_job_schedule_difficulty.md) |
| 221 | [Maximum coins from removing balloons in any order](arrays/max_burst_balloon_coins.py) | O(n cubed) time, O(n squared) space | [Explanation](notes/max_burst_balloon_coins.md) |
| 222 | [Minimum triangulation score of a cyclic value array](arrays/minimum_triangulation_score.py) | O(n cubed) time, O(n squared) space | [Explanation](notes/minimum_triangulation_score.md) |
| 223 | [Minimum cost to merge adjacent groups of k piles](arrays/minimum_adjacent_k_merge_cost.py) | O(n cubed) time, O(n squared) space | [Explanation](notes/minimum_adjacent_k_merge_cost.md) |
| 224 | [Partition an array into equal pairs or valid triples](arrays/has_valid_block_partition.py) | O(n) time, O(n) space | [Explanation](notes/has_valid_block_partition.md) |
| 225 | [Maximum subarray sum after squaring exactly one element](arrays/max_subarray_one_square.py) | O(n) time, O(1) space | [Explanation](notes/max_subarray_one_square.md) |
| 226 | [Largest array total after one matching segment exchange](arrays/max_spliced_array_sum.py) | O(n) time, O(1) auxiliary space | [Explanation](notes/max_spliced_array_sum.md) |
| 227 | [Maximum forward path sum across two sorted arrays](arrays/max_two_array_path_sum.py) | O(n + m) time, O(1) auxiliary space | [Explanation](notes/max_two_array_path_sum.md) |
| 228 | [Minimize the range under parity-based value operations](arrays/minimum_array_deviation.py) | O(n log(M + 1) log(n + 1)) time, O(n) space | [Explanation](notes/minimum_array_deviation.md) |
| 229 | [Smallest value range covering every sorted input array](arrays/smallest_covering_range.py) | O(N + N log(k + 1)) time, O(k) space | [Explanation](notes/smallest_covering_range.md) |
| 230 | [Kth smallest element of a row-and-column sorted matrix](arrays/kth_smallest_sorted_matrix.py) | O(rc + k log(r + 1)) time, O(r) space | [Explanation](notes/kth_smallest_sorted_matrix.md) |
| 231 | [Read a rectangular array in clockwise spiral order](arrays/spiral_matrix_values.py) | O(r + rc) time, O(rc) output space | [Explanation](notes/spiral_matrix_values.md) |
| 232 | [Rotate a square array clockwise in place](arrays/rotate_square_clockwise.py) | O(n squared) time, O(1) auxiliary space | [Explanation](notes/rotate_square_clockwise.md) |
| 233 | [Zero every row and column containing an original zero](arrays/zero_matrix_rows_columns.py) | O(r + rc) time, O(1) auxiliary space | [Explanation](notes/zero_matrix_rows_columns.md) |
| 234 | [Largest all-one rectangle in a binary matrix](arrays/max_binary_matrix_rectangle.py) | O(r + rc) time, O(c) auxiliary space | [Explanation](notes/max_binary_matrix_rectangle.md) |
| 235 | [Count all square submatrices filled with ones](arrays/count_all_one_squares.py) | O(r + rc) time, O(c) auxiliary space | [Explanation](notes/count_all_one_squares.md) |
| 236 | [Answer half-open rectangle sums with two-dimensional prefixes](arrays/matrix_rectangle_sums.py) | O(r + rc + q) time, O((r + 1)(c + 1) + q) space | [Explanation](notes/matrix_rectangle_sums.md) |
| 237 | [Count rectangular submatrices with a target sum](arrays/count_target_submatrices.py) | O(r + r squared c) expected time, O(c) auxiliary space | [Explanation](notes/count_target_submatrices.md) |
| 238 | [Maximum sum of a nonempty rectangular submatrix](arrays/max_submatrix_sum.py) | O(r + r squared c) time, O(c) auxiliary space | [Explanation](notes/max_submatrix_sum.md) |
| 239 | [Largest rectangular sum not exceeding a limit](arrays/max_rectangle_sum_bounded.py) | O(r + r squared c squared) time, O(c) auxiliary space | [Explanation](notes/max_rectangle_sum_bounded.md) |
| 240 | [Minimum right-and-down path sum through a matrix](arrays/minimum_grid_path_sum.py) | O(r + rc) time, O(c) auxiliary space | [Explanation](notes/minimum_grid_path_sum.md) |
| 241 | [Count right-and-down paths avoiding blocked cells](arrays/count_grid_paths_obstacles.py) | O(r + rc) time, O(c) auxiliary space | [Explanation](notes/count_grid_paths_obstacles.md) |
| 242 | [Minimum top-to-bottom path with neighboring columns](arrays/minimum_falling_path_sum.py) | O(r + rc) time, O(c) auxiliary space | [Explanation](notes/minimum_falling_path_sum.md) |
| 243 | [Longest strictly increasing path through adjacent cells](arrays/longest_increasing_matrix_path.py) | O(r + rc) time, O(rc) space | [Explanation](notes/longest_increasing_matrix_path.md) |
| 244 | [Traverse matrix diagonals in alternating directions](arrays/diagonal_zigzag_values.py) | O(r + rc) time, O(rc) output space | [Explanation](notes/diagonal_zigzag_values.md) |
| 245 | [Sum the clipped square neighborhood of every matrix cell](arrays/matrix_block_sums.py) | O(r + rc) time, O((r + 1)(c + 1)) space | [Explanation](notes/matrix_block_sums.md) |
| 246 | [Count negatives in a nonincreasing row-and-column matrix](arrays/count_sorted_matrix_negatives.py) | O(r + c) time, O(1) space | [Explanation](notes/count_sorted_matrix_negatives.md) |
| 247 | [Search a row-and-column sorted matrix by its boundary](arrays/contains_sorted_matrix_value.py) | O(r + c) time, O(1) space | [Explanation](notes/contains_sorted_matrix_value.md) |
| 248 | [Reshape a rectangular array while preserving row-major order](arrays/reshape_rectangular_array.py) | O(r + R + rc) time, O(R + rc) output space | [Explanation](notes/reshape_rectangular_array.md) |
| 249 | [Count splits into three nonempty equal-sum array parts](arrays/count_three_equal_sum_partitions.py) | O(n) time, O(1) space | [Explanation](notes/count_three_equal_sum_partitions.md) |
| 250 | [Length of the shortest roll sequence absent as a subsequence](arrays/shortest_missing_roll_sequence.py) | Expected O(n) time, O(min(n, k)) space | [Explanation](notes/shortest_missing_roll_sequence.md) |
| 251 | [Maximum signed subset sum divisible by a chosen modulus](arrays/max_subset_sum_divisible.py) | O(nm) time, O(m) space | [Explanation](notes/max_subset_sum_divisible.md) |
| 252 | [Fewest reusable coin denominations needed for a target](arrays/minimum_coin_count.py) | O(n + d log d + dT + T) time, O(d + T) space | [Explanation](notes/minimum_coin_count.md) |
| 253 | [Count unordered reusable-coin combinations for a target](arrays/count_coin_combinations.py) | O(n + d log d + dT + T) time, O(d + T) space | [Explanation](notes/count_coin_combinations.md) |
| 254 | [Count ordered sequences of reusable array values with a target sum](arrays/count_ordered_target_sums.py) | O(n + d log d + dT + T) time, O(d + T) space | [Explanation](notes/count_ordered_target_sums.md) |
| 255 | [Longest subsequence where each value sums the preceding two](arrays/longest_fibonacci_subsequence.py) | Expected O(n squared) time, O(n squared) space | [Explanation](notes/longest_fibonacci_subsequence.md) |
| 256 | [Longest reorderable chain of repeated squaring](arrays/longest_square_streak.py) | O(n + u log u) arithmetic operations, O(u) space | [Explanation](notes/longest_square_streak.md) |
| 257 | [Maximum nesting chain of width-height pairs](arrays/maximum_envelope_nesting.py) | O(n log(n + 1)) time, O(n) space | [Explanation](notes/maximum_envelope_nesting.md) |
| 258 | [Reconstruct indices of a longest increasing subsequence](arrays/reconstruct_lis_indices.py) | O(n log(n + 1)) time, O(n) space | [Explanation](notes/reconstruct_lis_indices.md) |
| 259 | [Longest strictly increasing subsequence common to two arrays](arrays/longest_common_increasing_subsequence.py) | O(nm) time, O(m) space | [Explanation](notes/longest_common_increasing_subsequence.md) |
| 260 | [Delete the fewest values until the minimum divides another array](arrays/minimum_deletions_for_divisor.py) | O(n log n + m) GCD/arithmetic operations, O(n) space | [Explanation](notes/minimum_deletions_for_divisor.md) |
| 261 | [Fewest neighbor-GCD replacements to make every value one](arrays/minimum_neighbor_gcd_operations.py) | O(n squared) GCD operations, O(1) auxiliary space | [Explanation](notes/minimum_neighbor_gcd_operations.md) |
| 262 | [Maximize round-weighted GCD scores over disjoint pairs](arrays/max_weighted_gcd_pairing.py) | O(n squared 2^n) time, O(2^n + n squared) space | [Explanation](notes/max_weighted_gcd_pairing.md) |
| 263 | [Count distinct nonempty value subsequences](arrays/count_distinct_value_subsequences.py) | Expected O(n) arithmetic operations, O(n) auxiliary slots | [Explanation](notes/count_distinct_value_subsequences.md) |
| 264 | [Select a ranked permutation of distinct array values](arrays/kth_lexicographic_permutation.py) | O(n squared) arithmetic/list operations, O(n) auxiliary slots | [Explanation](notes/kth_lexicographic_permutation.md) |
| 265 | [Rank an array among its distinct multiset permutations](arrays/multiset_permutation_rank.py) | O(nu + n + u log u) arithmetic operations, O(u) auxiliary slots | [Explanation](notes/multiset_permutation_rank.md) |
| 266 | [Pair two arrays to minimize total absolute difference](arrays/minimum_absolute_pairing_cost.py) | O(n log n) time, O(n) space | [Explanation](notes/minimum_absolute_pairing_cost.md) |
| 267 | [Reorder values to maximize the total of requested ranges](arrays/maximize_requested_range_sum.py) | O(n log n + q) time, O(n) space | [Explanation](notes/maximize_requested_range_sum.md) |
| 268 | [Fewest same-index swaps making both arrays strictly increasing](arrays/minimum_swaps_increasing_arrays.py) | O(n) time, O(1) auxiliary space | [Explanation](notes/minimum_swaps_increasing_arrays.md) |
| 269 | [Minimum radius-array taps covering a continuous garden](arrays/minimum_garden_taps.py) | O(n) time, O(n) space | [Explanation](notes/minimum_garden_taps.md) |
| 270 | [Minimum cost of one-day, seven-day and thirty-day travel passes](arrays/minimum_travel_ticket_cost.py) | O(n log(n + 1)) time, O(n) space | [Explanation](notes/minimum_travel_ticket_cost.md) |
| 271 | [Assign reusable jobs to workers for maximum total profit](arrays/max_worker_assignment_profit.py) | O(n log n + m log m) time, O(n + m) space | [Explanation](notes/max_worker_assignment_profit.md) |
| 272 | [Count subarrays whose lower median is a given distinct value](arrays/count_subarrays_median_value.py) | Expected O(n) time, O(n) space | [Explanation](notes/count_subarrays_median_value.md) |
| 273 | [Count windows whose sum times length is below a limit](arrays/count_subarrays_below_score.py) | O(n) time, O(1) space | [Explanation](notes/count_subarrays_below_score.md) |
| 274 | [Fewest deletions leaving an even array of unequal neighbor pairs](arrays/minimum_deletions_unequal_pairs.py) | O(n) time, O(1) space | [Explanation](notes/minimum_deletions_unequal_pairs.md) |
| 275 | [Empty an array by removing equal-value pairs or triples](arrays/minimum_equal_group_removals.py) | Expected O(n) time, O(n) space | [Explanation](notes/minimum_equal_group_removals.md) |
| 276 | [Maximum increasing-size groups under per-value usage limits](arrays/maximum_increasing_usage_groups.py) | O(n log n) time, O(n) space | [Explanation](notes/maximum_increasing_usage_groups.md) |
| 277 | [Minimum cross-array swap cost to equalize two multisets](arrays/minimum_basket_swap_cost.py) | O(n log n) time, O(n) space | [Explanation](notes/minimum_basket_swap_cost.md) |
| 278 | [Build a nonnegative target using unit subarray increments](arrays/minimum_range_increments.py) | O(n) time, O(1) space | [Explanation](notes/minimum_range_increments.md) |
| 279 | [Transform one array into another with unit interval additions](arrays/minimum_signed_range_operations.py) | O(n) time, O(1) auxiliary space | [Explanation](notes/minimum_signed_range_operations.md) |
| 280 | [Count strict 1324-pattern index quadruplets](arrays/count_1324_quadruplets.py) | O(n squared) time, O(n) space | [Explanation](notes/count_1324_quadruplets.md) |
| 281 | [Split an array into two nonempty groups with equal averages](arrays/can_split_same_average.py) | Expected O(n squared R) time, O(nR) space | [Explanation](notes/can_split_same_average.md) |
| 282 | [Smallest distance from a target to any subset sum](arrays/closest_subset_sum_difference.py) | O(n 2^ceil(n/2)) time, O(2^ceil(n/2)) space | [Explanation](notes/closest_subset_sum_difference.md) |
| 283 | [Partition into equal-sized groups with minimum sum difference](arrays/minimum_balanced_partition_difference.py) | O(n 2^(n/2)) time, O(2^(n/2)) space | [Explanation](notes/minimum_balanced_partition_difference.md) |
| 284 | [Count contiguous partitions that never split equal values](arrays/count_value_disjoint_partitions.py) | Expected O(n) arithmetic operations, O(n) space | [Explanation](notes/count_value_disjoint_partitions.md) |
| 285 | [Count nonempty index subsets avoiding a fixed value difference](arrays/count_subsets_avoiding_difference.py) | O(n + u log u) arithmetic operations, O(u) auxiliary slots | [Explanation](notes/count_subsets_avoiding_difference.md) |
| 286 | [Count distinct permutations whose neighbor sums are perfect squares](arrays/count_square_sum_permutations.py) | O(n squared 2^n) state-transition operations, O(n 2^n + n squared) space | [Explanation](notes/count_square_sum_permutations.md) |
| 287 | [Sort an array in place using a binary max heap](arrays/heap_sort_in_place.py) | O(n log(n + 1)) time, O(1) auxiliary space | [Explanation](notes/heap_sort_in_place.md) |
| 288 | [Sort by iteratively merging runs of doubling length](arrays/bottom_up_merge_sort.py) | O(n log(n + 1)) time, O(n) space | [Explanation](notes/bottom_up_merge_sort.md) |
| 289 | [Sort signed integers with stable byte-wise radix passes](arrays/signed_radix_sort.py) | O((n + 256)B) digit operations, O(n + 256) space | [Explanation](notes/signed_radix_sort.md) |
| 290 | [Stably sort integer-key records with bounded keys](arrays/stable_counting_sort_records.py) | O(n + k) time, O(n + k) space | [Explanation](notes/stable_counting_sort_records.md) |
| 291 | [Select an order statistic using three-way in-place partitioning](arrays/quickselect_three_way.py) | O(n) typical, O(n squared) worst-case time, O(1) auxiliary space | [Explanation](notes/quickselect_three_way.md) |
| 292 | [Rearrange values in place using a destination permutation](arrays/apply_index_permutation.py) | O(n) time, O(n) auxiliary space | [Explanation](notes/apply_index_permutation.md) |
| 293 | [Construct the inverse of an index permutation](arrays/inverse_index_permutation.py) | O(n) time, O(n) space | [Explanation](notes/inverse_index_permutation.md) |
| 294 | [Raise an index permutation to any signed integer power](arrays/index_permutation_power.py) | O(n) index operations, O(n) space | [Explanation](notes/index_permutation_power.md) |
| 295 | [Move to the previous lexicographic array permutation in place](arrays/previous_permutation.py) | O(n) time, O(1) auxiliary space | [Explanation](notes/previous_permutation.md) |
| 296 | [Partition an array into less-than, equal and greater-than regions](arrays/partition_around_pivot.py) | O(n) time, O(1) auxiliary space | [Explanation](notes/partition_around_pivot.md) |
| 297 | [Rearrange an array into alternating non-strict peaks and valleys](arrays/wiggle_sort_non_strict.py) | O(n) time, O(1) auxiliary space | [Explanation](notes/wiggle_sort_non_strict.md) |
| 298 | [Select the k smallest array values in sorted order](arrays/smallest_k_values.py) | O(n log(k + 1) + k) time, O(k) space | [Explanation](notes/smallest_k_values.md) |
| 299 | [Select the most frequent values with deterministic ties](arrays/top_k_frequent_values.py) | O(n + u log(k + 1) + k log(k + 1)) time, O(u + k) space | [Explanation](notes/top_k_frequent_values.md) |
| 300 | [Find missing domain values using reversible sign marking](arrays/missing_numbers_one_to_n.py) | O(n) time, O(1) auxiliary space beyond output | [Explanation](notes/missing_numbers_one_to_n.md) |
| 301 | [Find a repeated domain value by cycle detection](arrays/find_duplicate_cycle.py) | O(n) time, O(1) space | [Explanation](notes/find_duplicate_cycle.md) |
| 302 | [Find all values occurring more than one third of the time](arrays/majority_over_third.py) | O(n) time, O(1) auxiliary space | [Explanation](notes/majority_over_third.md) |
| 303 | [Count specified values inside many half-open array ranges](arrays/range_value_frequencies.py) | O(n + q log(n + 1)) time, O(n + q) space | [Explanation](notes/range_value_frequencies.md) |
| 304 | [Count values above query thresholds inside array ranges](arrays/offline_range_greater_counts.py) | O((n + q) log(n + q + 2)) time, O(n + q) space | [Explanation](notes/offline_range_greater_counts.md) |
| 305 | [Shortest window containing a required multiset of values](arrays/minimum_multiset_cover_window.py) | Expected O(n + m) time, O(u) auxiliary space | [Explanation](notes/minimum_multiset_cover_window.md) |
| 306 | [Shortest contiguous window containing an ordered subsequence](arrays/shortest_subsequence_window.py) | O(nm) time, O(m) auxiliary space | [Explanation](notes/shortest_subsequence_window.md) |
| 307 | [Count nonempty index subsets attaining the largest bitwise OR](arrays/count_maximum_or_subsets.py) | Expected O(nR) map/bitwise operations, O(R) states | [Explanation](notes/count_maximum_or_subsets.md) |
| 308 | [Sum XOR results over every index subset](arrays/sum_subset_xors.py) | O(n) bitwise operations, O(1) auxiliary integer slots | [Explanation](notes/sum_subset_xors.md) |
| 309 | [Shortest window at each index attaining its entire suffix OR](arrays/shortest_suffix_or_windows.py) | O(nB) arithmetic/bitwise operations, O(B) auxiliary space plus output | [Explanation](notes/shortest_suffix_or_windows.md) |
| 310 | [Longest window attaining the maximum possible subarray AND](arrays/longest_maximum_and_subarray.py) | O(n) time, O(1) auxiliary space | [Explanation](notes/longest_maximum_and_subarray.md) |
| 311 | [Count contiguous subarrays with a specified bitwise AND](arrays/count_subarrays_and_value.py) | Expected O(nB) map/bitwise operations, O(B) states | [Explanation](notes/count_subarrays_and_value.md) |
| 312 | [Closest bitwise-AND window value to a target](arrays/closest_subarray_and_difference.py) | Expected O(nB) set/bitwise operations, O(B) states | [Explanation](notes/closest_subarray_and_difference.md) |
| 313 | [Count index pairs whose XOR lies in an inclusive interval](arrays/count_pairs_xor_interval.py) | O(nB) arithmetic/bitwise operations, O(nB) space | [Explanation](notes/count_pairs_xor_interval.md) |
| 314 | [Answer maximum-XOR queries with value upper limits](arrays/max_xor_under_limits.py) | O(n log n + q log q + (n + q)B) time, O(nB + q) space | [Explanation](notes/max_xor_under_limits.md) |
| 315 | [Largest XOR over all contiguous nonempty subarrays](arrays/maximum_subarray_xor.py) | O(nB) arithmetic/bitwise operations, O(nB) space | [Explanation](notes/maximum_subarray_xor.md) |
| 316 | [Largest array OR after shifting one chosen value](arrays/maximum_or_one_shift.py) | O(n) bitwise operations, O(n) auxiliary integer slots | [Explanation](notes/maximum_or_one_shift.md) |
| 317 | [Answer static range AND queries with a sparse table](arrays/range_bitwise_and_queries.py) | O(n log(n + 1) + q) bitwise operations, O(n log(n + 1) + q) space | [Explanation](notes/range_bitwise_and_queries.md) |
| 318 | [Largest pair sum among values with equal decimal digit sums](arrays/max_pair_sum_equal_digit_sum.py) | O(nD) digit operations, O(n) space | [Explanation](notes/max_pair_sum_equal_digit_sum.md) |
| 319 | [Minimize squared paired differences with a unit-change budget](arrays/minimum_squared_pair_difference.py) | O(n log(D + 1)) time, O(n) space | [Explanation](notes/minimum_squared_pair_difference.md) |
| 320 | [Largest product of three distinct-index array elements](arrays/maximum_product_three_values.py) | O(n) time, O(1) auxiliary space | [Explanation](notes/maximum_product_three_values.md) |
| 321 | [Count index triplets below a strict sum threshold](arrays/count_triplets_below_sum.py) | O(n squared) time, O(n) space | [Explanation](notes/count_triplets_below_sum.md) |
| 322 | [Count target-sum triplets with duplicate index multiplicities](arrays/count_triplets_target_multiplicity.py) | O(n + u squared) time, O(u) space | [Explanation](notes/count_triplets_target_multiplicity.md) |
| 323 | [Count all strictly smaller array elements for each position](arrays/count_smaller_values.py) | O(n + u log u) time, O(n + u) space | [Explanation](notes/count_smaller_values.md) |
| 324 | [Choose k array elements with the smallest value range](arrays/minimum_k_value_spread.py) | O(n log n) time, O(n) space | [Explanation](notes/minimum_k_value_spread.md) |
| 325 | [Largest difference between values from different sorted arrays](arrays/maximum_distance_between_arrays.py) | O(m) time, O(1) auxiliary space | [Explanation](notes/maximum_distance_between_arrays.md) |
| 326 | [Smallest common heater radius covering all house positions](arrays/minimum_heater_radius.py) | O(m log m + n log(m + 1)) time, O(m) space | [Explanation](notes/minimum_heater_radius.md) |
| 327 | [Sum fixed-width windows starting at every circular position](arrays/circular_window_sums.py) | O(n) time, O(n) output space | [Explanation](notes/circular_window_sums.md) |
| 328 | [Compute sliding sums with weights one through the window width](arrays/sliding_position_weighted_sums.py) | O(n) time, O(n) output space | [Explanation](notes/sliding_position_weighted_sums.md) |
| 329 | [Count distinct values in each fixed-width window](arrays/sliding_distinct_counts.py) | Expected O(n) time, O(min(n, k)) auxiliary space plus output | [Explanation](notes/sliding_distinct_counts.md) |
| 330 | [Select a ranked value in every fixed-size window](arrays/sliding_kth_smallest.py) | O(nw + w log w) time, O(w) auxiliary space plus output | [Explanation](notes/sliding_kth_smallest.md) |
| 331 | [Longest window with every value frequency at most k](arrays/longest_frequency_capped_window.py) | Expected O(n) time, O(n) space | [Explanation](notes/longest_frequency_capped_window.md) |
| 332 | [Count all contiguous windows containing distinct values](arrays/count_duplicate_free_subarrays.py) | Expected O(n) time, O(n) space | [Explanation](notes/count_duplicate_free_subarrays.md) |
| 333 | [Count subarrays whose sum equals their length](arrays/count_sum_equals_length_subarrays.py) | Expected O(n) time, O(n) space | [Explanation](notes/count_sum_equals_length_subarrays.md) |
| 334 | [Longest subarray with average at least an integer threshold](arrays/longest_average_threshold_window.py) | O(n) time, O(n) space | [Explanation](notes/longest_average_threshold_window.md) |
| 335 | [Find the exact largest average of a fixed-size window](arrays/maximum_fixed_window_average.py) | O(n) arithmetic operations, O(1) auxiliary space | [Explanation](notes/maximum_fixed_window_average.md) |
| 336 | [Maximum subarray sum with a minimum required length](arrays/maximum_sum_at_least_length.py) | O(n) time, O(n) space | [Explanation](notes/maximum_sum_at_least_length.md) |
| 337 | [Maximize two value differences plus an index distance](arrays/maximum_absolute_pair_expression.py) | O(n) time, O(1) auxiliary space | [Explanation](notes/maximum_absolute_pair_expression.md) |
| 338 | [Largest sum of exactly three increasing subsequence values](arrays/maximum_increasing_triplet_sum.py) | O(n log(n + 1)) time, O(n) space | [Explanation](notes/maximum_increasing_triplet_sum.md) |
| 339 | [Smallest product of two distinct-index values](arrays/minimum_product_pair.py) | O(n) time, O(1) auxiliary space | [Explanation](notes/minimum_product_pair.md) |
| 340 | [Minimize the range after adding or subtracting k at each index](arrays/minimum_range_after_signed_adjustments.py) | O(n log n) time, O(n) space | [Explanation](notes/minimum_range_after_signed_adjustments.md) |
| 341 | [Remove adjacent equal colors at minimum deletion cost](arrays/minimum_adjacent_color_removal_cost.py) | O(n) time, O(1) auxiliary space | [Explanation](notes/minimum_adjacent_color_removal_cost.md) |
| 342 | [Recover array values from their prefix XORs](arrays/recover_from_prefix_xors.py) | O(n) bitwise operations, O(n) output space | [Explanation](notes/recover_from_prefix_xors.md) |
| 343 | [Count index subsets with a requested XOR result](arrays/count_subsets_target_xor.py) | Expected O(nR) map/bitwise operations, O(R) states | [Explanation](notes/count_subsets_target_xor.md) |
| 344 | [Pair two arrays to minimize their total XOR cost](arrays/minimum_xor_pairing_sum.py) | O(n 2^n) state transitions, O(2^n) space | [Explanation](notes/minimum_xor_pairing_sum.md) |
| 345 | [Assign line positions to capacity-limited factories at minimum distance](arrays/minimum_robot_factory_distance.py) | O(n log n + m log m + mn squared) time, O(n + m) space | [Explanation](notes/minimum_robot_factory_distance.md) |
| 346 | [Partition positive array elements into k equal-sum groups](arrays/can_partition_k_equal_sums.py) | O(n 2^n) time, O(2^n) space | [Explanation](notes/can_partition_k_equal_sums.md) |
| 347 | [Count plus-or-minus sign assignments reaching a target](arrays/count_target_sign_assignments.py) | Expected O(nR) time, O(R) space | [Explanation](notes/count_target_sign_assignments.md) |
| 348 | [Maximize the array sum after exactly k sign reversals](arrays/maximum_sum_exact_negations.py) | O(n log n) time, O(n) space | [Explanation](notes/maximum_sum_exact_negations.md) |
| 349 | [Equalize values by incrementing all but one per move](arrays/minimum_all_but_one_increments.py) | O(n) time, O(1) space | [Explanation](notes/minimum_all_but_one_increments.md) |
| 350 | [Maximize score by repeatedly taking a value and replacing it by its ceiling third](arrays/maximum_score_repeated_thirds.py) | O(n + k log(n + 1)) heap operations, O(n) space | [Explanation](notes/maximum_score_repeated_thirds.md) |
| 351 | [Simulate repeated minimum-value multiplication with index ties](arrays/repeated_minimum_multiplication.py) | O(n + k log(n + 1)) heap operations, O(n) space | [Explanation](notes/repeated_minimum_multiplication.md) |
| 352 | [Minimize pile totals by repeatedly removing half of a pile](arrays/minimum_stones_after_halving.py) | O(n + k log(n + 1)) heap operations, O(n) space | [Explanation](notes/minimum_stones_after_halving.md) |
| 353 | [Select a ranked fraction formed by two sorted positive values](arrays/kth_smallest_array_fraction.py) | O(n + k log(n + 1)) rational/heap operations, O(n) space | [Explanation](notes/kth_smallest_array_fraction.md) |
| 354 | [Count closed intervals covering each query position](arrays/closed_interval_coverage_counts.py) | O(n log n + q log(n + 1)) time, O(n + q) space | [Explanation](notes/closed_interval_coverage_counts.md) |
| 355 | [Find the shortest closed interval covering each query](arrays/smallest_covering_interval_lengths.py) | O(n log n + q log q) time, O(n + q) space | [Explanation](notes/smallest_covering_interval_lengths.md) |
| 356 | [Find the earliest-starting interval at or beyond each end](arrays/right_interval_indices.py) | O(n log(n + 1)) time, O(n) space | [Explanation](notes/right_interval_indices.md) |
| 357 | [Maximum subarray sum with one optionally scaled inner segment](arrays/max_subarray_scaled_segment.py) | O(n) time, O(1) space | [Explanation](notes/max_subarray_scaled_segment.md) |
| 358 | [Maximize a paired dot product by reversing one array segment](arrays/max_dot_product_after_reversal.py) | O(n squared) time, O(1) auxiliary space | [Explanation](notes/max_dot_product_after_reversal.md) |
| 359 | [Maximize adjacent absolute differences with one reversal](arrays/max_adjacent_distance_after_reversal.py) | O(n) time, O(1) space | [Explanation](notes/max_adjacent_distance_after_reversal.md) |
| 360 | [Remove the fewest values so maximum is at most a multiple of minimum](arrays/minimum_removals_bounded_ratio.py) | O(n log n) time, O(n) space | [Explanation](notes/minimum_removals_bounded_ratio.md) |
| 361 | [Longest subarray whose sum is divisible by a modulus](arrays/longest_divisible_sum_window.py) | Expected O(n) time, O(min(n, m)) space | [Explanation](notes/longest_divisible_sum_window.md) |
| 362 | [Maximum subarray sum with equal endpoint values](arrays/max_sum_equal_endpoint_window.py) | Expected O(n) time, O(n) space | [Explanation](notes/max_sum_equal_endpoint_window.md) |
| 363 | [Sum the sums of every contiguous subarray](arrays/sum_all_subarray_sums.py) | O(n) arithmetic operations, O(1) auxiliary space | [Explanation](notes/sum_all_subarray_sums.md) |
| 364 | [Sum the products of every contiguous subarray](arrays/sum_all_subarray_products.py) | O(n) arithmetic operations, O(1) auxiliary integer slots | [Explanation](notes/sum_all_subarray_products.md) |
| 365 | [Sum XOR values over every contiguous subarray](arrays/sum_all_subarray_xors.py) | O(nB) arithmetic/bitwise operations, O(B) auxiliary integer slots | [Explanation](notes/sum_all_subarray_xors.md) |
| 366 | [Sum bitwise OR values over every contiguous subarray](arrays/sum_all_subarray_ors.py) | O(nB) arithmetic/bitwise operations, O(B) auxiliary integer slots | [Explanation](notes/sum_all_subarray_ors.md) |
| 367 | [Sum bitwise AND values over every contiguous subarray](arrays/sum_all_subarray_ands.py) | O(nB) arithmetic/bitwise operations, O(B) auxiliary integer slots | [Explanation](notes/sum_all_subarray_ands.md) |
| 368 | [Sum XOR values across all unordered index pairs](arrays/sum_pairwise_xors.py) | O(nB) arithmetic/bitwise operations, O(1) auxiliary integer slots | [Explanation](notes/sum_pairwise_xors.md) |
| 369 | [Choose a circular rotation maximizing mismatched positions](arrays/maximum_rotation_hamming_distance.py) | O(n squared) time, O(1) auxiliary space | [Explanation](notes/maximum_rotation_hamming_distance.md) |
| 370 | [Find the left rotation scoring most values at or below their indices](arrays/best_rotation_index_score.py) | O(n) time, O(n) space | [Explanation](notes/best_rotation_index_score.md) |
| 371 | [Largest window minimum for every possible window length](arrays/maximum_window_minimums.py) | O(n) time, O(n) space | [Explanation](notes/maximum_window_minimums.md) |
| 372 | [Find the second strictly greater value to the right](arrays/second_greater_right.py) | O(n) time, O(n) space | [Explanation](notes/second_greater_right.md) |
| 373 | [Find the nearest strictly smaller predecessor at each index](arrays/previous_smaller_indices.py) | O(n) time, O(n) space | [Explanation](notes/previous_smaller_indices.md) |
| 374 | [Count visible height pairs allowing equal-height intermediates](arrays/count_visible_height_pairs.py) | O(n) time, O(n) space | [Explanation](notes/count_visible_height_pairs.md) |
| 375 | [Count strictly increasing index subsequences of every length](arrays/count_increasing_subsequences.py) | O(n log(n + 1)) arithmetic operations, O(n) space | [Explanation](notes/count_increasing_subsequences.md) |
| 376 | [Longest subsequence with strictly increasing successive differences](arrays/longest_convex_subsequence.py) | O(n cubed) time, O(n squared) space | [Explanation](notes/longest_convex_subsequence.md) |
| 377 | [Longest subsequence with bounded changes between successive values](arrays/longest_bounded_step_subsequence.py) | O(n squared) time, O(n) space | [Explanation](notes/longest_bounded_step_subsequence.md) |
| 378 | [Count decompositions into opposite-monotone nonnegative arrays](arrays/count_monotone_sum_decompositions.py) | O(n + sum(values)) arithmetic operations, O(M + 1) space | [Explanation](notes/count_monotone_sum_decompositions.md) |
| 379 | [Count contiguous partitions whose blocks have bounded value spread](arrays/count_bounded_spread_partitions.py) | O(n) deque/arithmetic operations, O(n) space | [Explanation](notes/count_bounded_spread_partitions.md) |
| 380 | [Maximum sum of exactly k disjoint nonempty subarrays](arrays/max_sum_k_disjoint_subarrays.py) | O(nk) time, O(k) space | [Explanation](notes/max_sum_k_disjoint_subarrays.md) |
| 381 | [Partition an array with duplicate penalties](arrays/minimum_trimmed_partition_cost.py) | O(n²) time, O(n) space | [Explanation](notes/minimum_trimmed_partition_cost.md) |
| 382 | [Count distinct subarrays with limited divisible elements](arrays/count_distinct_subarrays_limited_divisible.py) | O(n²) expected time and space | [Explanation](notes/count_distinct_subarrays_limited_divisible.md) |
| 383 | [Select distinct values from distinct rows](arrays/max_unique_row_selection_sum.py) | O(N + u r 2^r) expected time, O(u r + 2^r) space | [Explanation](notes/max_unique_row_selection_sum.md) |
| 384 | [Maximize row selections with column movement costs](arrays/max_matrix_points_movement.py) | O(r + r c) time, O(c) space | [Explanation](notes/max_matrix_points_movement.md) |
| 385 | [Minimize a falling path with different consecutive columns](arrays/minimum_falling_path_different_columns.py) | O(r + r c) time, O(c) space | [Explanation](notes/minimum_falling_path_different_columns.md) |
| 386 | [Find the largest plus of ones](arrays/largest_binary_plus_order.py) | O(r + r c) time, O(r c) space | [Explanation](notes/largest_binary_plus_order.md) |
| 387 | [Find the largest square with an all-one border](arrays/largest_one_bordered_square.py) | O(r + r c min(r, c)) time, O(r c) space | [Explanation](notes/largest_one_bordered_square.md) |
| 388 | [Sort every downward-right matrix diagonal](arrays/sort_matrix_diagonals.py) | O(r + r c log(min(r, c) + 1)) time, O(r + r c) space including output | [Explanation](notes/sort_matrix_diagonals.md) |
| 389 | [Rotate each matrix perimeter ring](arrays/rotate_matrix_rings.py) | O(r + r c) time and space including output | [Explanation](notes/rotate_matrix_rings.md) |
| 390 | [Find the longest increasing path across grid columns](arrays/maximum_increasing_grid_moves.py) | O(r + r c) time, O(r) space | [Explanation](notes/maximum_increasing_grid_moves.md) |
| 391 | [Find the initial health needed for a grid path](arrays/minimum_initial_grid_health.py) | O(r + r c) time, O(c) space | [Explanation](notes/minimum_initial_grid_health.md) |
| 392 | [Count grid paths with a divisible sum](arrays/count_grid_paths_divisible_sum.py) | O(r + r c k) arithmetic operations, O(c k) integer slots | [Explanation](notes/count_grid_paths_divisible_sum.md) |
| 393 | [Find the greatest nonnegative grid path product](arrays/maximum_nonnegative_grid_product.py) | O(r + r c) arithmetic operations, O(c) integer slots | [Explanation](notes/maximum_nonnegative_grid_product.md) |
| 394 | [Count every all-one submatrix](arrays/count_all_one_submatrices.py) | O(r + r c) time, O(c) space | [Explanation](notes/count_all_one_submatrices.md) |
| 395 | [Find the longest straight line of ones](arrays/longest_binary_matrix_line.py) | O(r + r c) time, O(c) space | [Explanation](notes/longest_binary_matrix_line.md) |
| 396 | [Find the largest zero-sum submatrix area](arrays/largest_zero_sum_submatrix_area.py) | O(r + r² c) expected time, O(c) space | [Explanation](notes/largest_zero_sum_submatrix_area.md) |
| 397 | [Stably partition even values before odd values](arrays/stable_even_first.py) | O(n) time and output space | [Explanation](notes/stable_even_first.md) |
| 398 | [Interleave nonnegative and negative values stably](arrays/alternate_signs_stably.py) | O(n) time and space | [Explanation](notes/alternate_signs_stably.md) |
| 399 | [Merge sorted arrays into a unique union](arrays/sorted_unique_union.py) | O(n + m) time, O(n + m) output space | [Explanation](notes/sorted_unique_union.md) |
| 400 | [Find the multiplicity-aware symmetric difference](arrays/multiset_symmetric_difference.py) | O(n + m + u log(u + 1)) expected time, O(n + m) space | [Explanation](notes/multiset_symmetric_difference.md) |
| 401 | [Sort by a specified value priority](arrays/relative_priority_sort.py) | O(p + n log(n + 1)) expected time, O(p + n) space | [Explanation](notes/relative_priority_sort.md) |
| 402 | [Order values by increasing frequency with descending ties](arrays/sort_by_frequency.py) | O(n log(n + 1)) expected time, O(n) space | [Explanation](notes/sort_by_frequency.md) |
| 403 | [Find the closest pair of equal values by index](arrays/minimum_equal_value_distance.py) | O(n) expected time, O(n) space | [Explanation](notes/minimum_equal_value_distance.md) |
| 404 | [Find the nearest target distance at every index](arrays/nearest_target_distances.py) | O(n) time and output space | [Explanation](notes/nearest_target_distances.md) |
| 405 | [Encode consecutive equal-value runs](arrays/run_length_encode.py) | O(n) time, O(n) output space | [Explanation](notes/run_length_encode.md) |
| 406 | [Expand run-length encoded integer arrays](arrays/run_length_decode.py) | O(r + N) time, O(N) output space | [Explanation](notes/run_length_decode.md) |
| 407 | [Compose two index permutations](arrays/compose_index_permutations.py) | O(n) expected time and space | [Explanation](notes/compose_index_permutations.md) |
| 408 | [Find the permutation cycle length containing each index](arrays/permutation_cycle_lengths.py) | O(n) expected time and space | [Explanation](notes/permutation_cycle_lengths.md) |
| 409 | [Count adjacent swaps needed to transform distinct-value arrays](arrays/adjacent_swaps_between_permutations.py) | O(n log(n + 1)) expected time, O(n) space | [Explanation](notes/adjacent_swaps_between_permutations.md) |
| 410 | [Find the kth missing nonnegative integer](arrays/kth_missing_nonnegative.py) | O(log(n + 1)) time, O(1) space | [Explanation](notes/kth_missing_nonnegative.md) |
| 411 | [Find nearest target distances around a circular array](arrays/circular_target_distances.py) | O(n) time and output space | [Explanation](notes/circular_target_distances.md) |
| 412 | [Select the k closest values from a sorted array](arrays/closest_k_sorted_values.py) | O(log(n + 1) + k) time, O(k) output space | [Explanation](notes/closest_k_sorted_values.md) |
| 413 | [Find a target-sum pair in sorted input with constant space](arrays/sorted_two_sum_indices.py) | O(n) time, O(1) auxiliary space | [Explanation](notes/sorted_two_sum_indices.md) |
| 414 | [Find the largest cross-array pair sum below a bound](arrays/largest_cross_sum_below.py) | O(m log(m + 1) + n log(m + 1)) time, O(m) space | [Explanation](notes/largest_cross_sum_below.md) |
| 415 | [Find the smallest difference between two arrays](arrays/minimum_cross_array_difference.py) | O(n log(n + 1) + m log(m + 1)) time, O(n + m) space | [Explanation](notes/minimum_cross_array_difference.md) |
| 416 | [Merge many sorted arrays with a heap](arrays/merge_k_sorted_arrays.py) | O(k + N log(k + 1)) time, O(k) auxiliary space plus output | [Explanation](notes/merge_k_sorted_arrays.md) |
| 417 | [Find unique values shared by every sorted array](arrays/intersect_k_sorted_arrays.py) | O(k + N) time, O(m) auxiliary space plus output | [Explanation](notes/intersect_k_sorted_arrays.md) |
| 418 | [Find the longest strictly rising-then-falling window](arrays/longest_bitonic_subarray.py) | O(n) time, O(n) space | [Explanation](notes/longest_bitonic_subarray.md) |
| 419 | [Find the longest window alternating odd and even values](arrays/longest_alternating_parity_subarray.py) | O(n) time, O(1) space | [Explanation](notes/longest_alternating_parity_subarray.md) |
| 420 | [Find the longest window with equal zero, one, and two counts](arrays/longest_balanced_ternary.py) | O(n) expected time, O(n) space | [Explanation](notes/longest_balanced_ternary.md) |
| 421 | [Count windows with equal zero, one, and two counts](arrays/count_balanced_ternary_subarrays.py) | O(n) expected time, O(n) space | [Explanation](notes/count_balanced_ternary_subarrays.md) |
| 422 | [Minimize flips to make a binary array nondecreasing](arrays/minimum_monotone_binary_flips.py) | O(n) time, O(1) space | [Explanation](notes/minimum_monotone_binary_flips.md) |
| 423 | [Minimize deletions to make an array nondecreasing](arrays/minimum_nondecreasing_deletions.py) | O(n log(n + 1)) time, O(n) space | [Explanation](notes/minimum_nondecreasing_deletions.md) |
| 424 | [Maximize a strict mountain subsequence sum](arrays/max_sum_bitonic_subsequence.py) | O(n squared) time, O(n) space | [Explanation](notes/max_sum_bitonic_subsequence.md) |
| 425 | [Count strict mountain index subsequences](arrays/count_bitonic_subsequences.py) | O(n squared) arithmetic operations, O(n) integer slots | [Explanation](notes/count_bitonic_subsequences.md) |
| 426 | [Find the cheapest strictly increasing index triplet](arrays/minimum_cost_increasing_triplet.py) | O(n squared) time, O(1) auxiliary space | [Explanation](notes/minimum_cost_increasing_triplet.md) |
| 427 | [Count strictly decreasing subsequences of a fixed length](arrays/count_decreasing_length_k.py) | O(n k log(n + 1)) arithmetic operations, O(n k) integer slots | [Explanation](notes/count_decreasing_length_k.md) |
| 428 | [Maximize the sum of an alternating-parity subsequence](arrays/max_sum_alternating_parity_subsequence.py) | O(n) time, O(1) space | [Explanation](notes/max_sum_alternating_parity_subsequence.md) |
| 429 | [Count fixed-size index subsets with a target sum](arrays/count_fixed_size_subset_sums.py) | O(n k R) expected arithmetic/map operations, O(k R) integer slots | [Explanation](notes/count_fixed_size_subset_sums.md) |
| 430 | [Sum value differences over every inversion](arrays/weighted_inversion_distance.py) | O(n log(n + 1)) expected time, O(n) space | [Explanation](notes/weighted_inversion_distance.md) |
| 431 | [Count index pairs increasing in both arrays](arrays/dominance_pair_count.py) | O(n log²(n + 1)) expected time, O(n log(n + 1)) space | [Explanation](notes/dominance_pair_count.md) |
| 432 | [Maximize a subarray sum after one optional adjacent swap](arrays/max_sum_one_adjacent_swap.py) | O(n) time, O(n) space | [Explanation](notes/max_sum_one_adjacent_swap.md) |
| 433 | [Count subarrays with an exact maximum-minus-minimum](arrays/count_subarrays_exact_range.py) | O(n) time, O(n) space | [Explanation](notes/count_subarrays_exact_range.md) |
| 434 | [Sum the distinct-value counts of all subarrays](arrays/total_subarray_distinct_counts.py) | O(n) expected time, O(n) space | [Explanation](notes/total_subarray_distinct_counts.md) |
| 435 | [Sum lengths of all subarrays having a target sum](arrays/sum_subarray_lengths_target_sum.py) | O(n) expected time, O(n) space | [Explanation](notes/sum_subarray_lengths_target_sum.md) |
| 436 | [Maximize a subarray sum with a limit on negative entries](arrays/maximum_sum_bounded_negative_count.py) | O(n) time, O(n) space | [Explanation](notes/maximum_sum_bounded_negative_count.md) |
| 437 | [Count signed subarray sums below a strict threshold](arrays/count_subarrays_sum_below.py) | O(n log(n + 1)) time, O(n) space | [Explanation](notes/count_subarrays_sum_below.md) |
| 438 | [Find the shortest exact-sum window with signed values](arrays/shortest_target_sum_window.py) | O(n) expected time, O(n) space | [Explanation](notes/shortest_target_sum_window.md) |
| 439 | [Count negative, zero, and positive subarray products](arrays/subarray_product_sign_counts.py) | O(n) time, O(1) space | [Explanation](notes/subarray_product_sign_counts.md) |
| 440 | [Count exact-product windows including signs and zeros](arrays/count_subarrays_product_equal.py) | O(n R) expected map/arithmetic operations, O(R) integer states | [Explanation](notes/count_subarrays_product_equal.md) |
| 441 | [Sum the GCD of every contiguous subarray](arrays/sum_subarray_gcds.py) | O(n R) expected map/GCD operations, O(R) states | [Explanation](notes/sum_subarray_gcds.md) |
| 442 | [Sum the LCM of every contiguous subarray](arrays/sum_subarray_lcms.py) | O(n R) expected map/LCM operations, O(R) integer states | [Explanation](notes/sum_subarray_lcms.md) |
| 443 | [Count index pairs with a specified GCD using a divisor sieve](arrays/count_pairs_gcd_target.py) | O(n + M log(M + 1)) time, O(n + M) space | [Explanation](notes/count_pairs_gcd_target.md) |
| 444 | [Count index subsets with a target GCD](arrays/count_subsets_gcd_target.py) | O(n R) expected map/GCD operations, O(R) integer states | [Explanation](notes/count_subsets_gcd_target.md) |
| 445 | [Find the smallest subset whose GCD is one](arrays/minimum_subset_gcd_one_size.py) | O(n R) expected map/GCD operations, O(R) space | [Explanation](notes/minimum_subset_gcd_one_size.md) |
| 446 | [Find the shortest contiguous window with GCD one](arrays/minimum_subarray_gcd_one_length.py) | O(n R) expected map/GCD operations, O(R) space | [Explanation](notes/minimum_subarray_gcd_one_length.md) |
| 447 | [Count index pairs with a divisible sum](arrays/count_pairs_sum_divisible.py) | O(n) expected time, O(min(n, m)) space | [Explanation](notes/count_pairs_sum_divisible.md) |
| 448 | [Answer range minimum-excluded-value queries offline](arrays/offline_range_mex.py) | O((n + q) log(n + q + 2)) time, O(n + q) space | [Explanation](notes/offline_range_mex.md) |
| 449 | [Answer static range GCD queries with a sparse table](arrays/range_gcd_queries.py) | O(n log(n + 1) + q) GCD operations, O(n log(n + 1) + q) space | [Explanation](notes/range_gcd_queries.md) |
| 450 | [Find the maximum XOR of any index subset](arrays/maximum_subset_xor.py) | O(n (B + 1)) bitwise/comparison operations, O(B + 1) integer slots | [Explanation](notes/maximum_subset_xor.md) |
| 451 | [Minimize the largest spread across exactly k contiguous blocks](arrays/minimum_partition_max_spread.py) | O(n log(D + 2)) time, O(1) space | [Explanation](notes/minimum_partition_max_spread.md) |
| 452 | [Minimize the sum of spreads over exactly k blocks](arrays/minimum_partition_sum_spreads.py) | O(k n squared) time, O(n) space | [Explanation](notes/minimum_partition_sum_spreads.md) |
| 453 | [Maximize k disjoint window sums with a minimum length](arrays/maximum_sum_k_min_length_windows.py) | O(k n) time, O(n) space | [Explanation](notes/maximum_sum_k_min_length_windows.md) |
| 454 | [Minimize squared segment sums over exactly k blocks](arrays/minimum_squared_partition_sum.py) | O(k n squared) arithmetic operations, O(n) integer slots | [Explanation](notes/minimum_squared_partition_sum.md) |
| 455 | [Find the longest subsequence whose neighbors share a factor](arrays/longest_shared_factor_subsequence.py) | O(n squared) GCD operations, O(n) space | [Explanation](notes/longest_shared_factor_subsequence.md) |
| 456 | [Find the longest window with limited equal-neighbor pairs](arrays/longest_window_equal_adjacent_budget.py) | O(n) time, O(1) space | [Explanation](notes/longest_window_equal_adjacent_budget.md) |
| 457 | [Minimize replacements to alternate two distinct values](arrays/minimum_changes_alternating_values.py) | O(n) expected time and space | [Explanation](notes/minimum_changes_alternating_values.md) |
| 458 | [Find the longest prefix equalized by deleting one occurrence](arrays/longest_equal_frequency_prefix.py) | O(n) expected time and space | [Explanation](notes/longest_equal_frequency_prefix.md) |
| 459 | [Minimize unit changes to set the upper median](arrays/minimum_median_adjustment_cost.py) | O(n log(n + 1)) time, O(n) space | [Explanation](notes/minimum_median_adjustment_cost.md) |
| 460 | [Count pairs whose absolute difference lies in an interval](arrays/count_pairs_difference_interval.py) | O(n log(n + 1)) time, O(n) space | [Explanation](notes/count_pairs_difference_interval.md) |
| 461 | [Maximize target frequency by adding to one contiguous range](arrays/maximum_target_frequency_after_range_add.py) | O(n) expected time, O(n) space | [Explanation](notes/maximum_target_frequency_after_range_add.md) |
| 462 | [Find all occurrences of an array pattern with KMP](arrays/find_subarray_occurrences.py) | O(n + m) time, O(m) auxiliary space plus output | [Explanation](notes/find_subarray_occurrences.md) |
| 463 | [Find all proper prefix-suffix border lengths](arrays/array_border_lengths.py) | O(n) time and space | [Explanation](notes/array_border_lengths.md) |
| 464 | [Find the shortest block that tiles an entire array](arrays/smallest_repeating_block_length.py) | O(n) time and space | [Explanation](notes/smallest_repeating_block_length.md) |
| 465 | [Locate the longest palindromic array window](arrays/longest_palindromic_subarray.py) | O(n squared) time, O(1) auxiliary space | [Explanation](notes/longest_palindromic_subarray.md) |
| 466 | [Count all palindromic array windows](arrays/count_palindromic_subarrays.py) | O(n) time and space | [Explanation](notes/count_palindromic_subarrays.md) |
| 467 | [Minimize cuts into palindromic array blocks](arrays/minimum_palindrome_partition_cuts.py) | O(n squared) time and space | [Explanation](notes/minimum_palindrome_partition_cuts.md) |
| 468 | [Find the longest palindromic index subsequence](arrays/longest_palindromic_subsequence_length.py) | O(n squared) time, O(n) space | [Explanation](notes/longest_palindromic_subsequence_length.md) |
| 469 | [Reconstruct a shortest common array supersequence](arrays/shortest_common_supersequence.py) | O((n + 1)(m + 1)) time and space | [Explanation](notes/shortest_common_supersequence.md) |
| 470 | [Compute insertion, deletion, and substitution distance between arrays](arrays/array_edit_distance.py) | O((n + 1)(m + 1)) time, O(min(n, m) + 1) space | [Explanation](notes/array_edit_distance.md) |
| 471 | [Minimize deleted value sums to make two arrays equal](arrays/minimum_delete_sum_equal_arrays.py) | O((n + 1)(m + 1)) time, O(m + 1) space | [Explanation](notes/minimum_delete_sum_equal_arrays.md) |
| 472 | [Count index embeddings of an array pattern](arrays/count_subsequence_embeddings.py) | O(n m + n + m) arithmetic operations, O(m + 1) integer slots | [Explanation](notes/count_subsequence_embeddings.md) |
| 473 | [Count distinct value subsequences of every length](arrays/distinct_subsequence_counts_by_length.py) | O(n squared) arithmetic operations, O(n u + n) integer slots | [Explanation](notes/distinct_subsequence_counts_by_length.md) |
| 474 | [Find the longest repeated window with disjoint occurrences](arrays/longest_repeated_nonoverlapping_subarray.py) | O(n squared) time, O(n) space | [Explanation](notes/longest_repeated_nonoverlapping_subarray.md) |
| 475 | [Maximize two fixed-width window sums with a required gap](arrays/max_sum_two_windows_gap.py) | O(n) time and space | [Explanation](notes/max_sum_two_windows_gap.md) |
| 476 | [Create k strict interior peaks using minimum increments](arrays/minimum_peak_increments.py) | O(n (k + 1)) time, O(n) space | [Explanation](notes/minimum_peak_increments.md) |
| 477 | [Select exactly k nonadjacent values with maximum sum](arrays/max_sum_exact_k_nonadjacent.py) | O(n k) time, O(k) space for k>0 | [Explanation](notes/max_sum_exact_k_nonadjacent.md) |
| 478 | [Minimize the maximum value among k nonadjacent selections](arrays/minimum_nonadjacent_capability.py) | O(n log(n + 1)) time, O(n) space | [Explanation](notes/minimum_nonadjacent_capability.md) |
| 479 | [Place k selections on a circle to maximize the minimum gap](arrays/maximum_circular_minimum_distance.py) | O(n log(n + 1) + n squared log(C + 1)) time, O(n) space | [Explanation](notes/maximum_circular_minimum_distance.md) |
| 480 | [Find the smallest positive sum no subset can form](arrays/smallest_unrepresentable_subset_sum.py) | O(n log(n + 1)) time, O(n) space | [Explanation](notes/smallest_unrepresentable_subset_sum.md) |
| 481 | [Count signed index subsets whose sum lies in an interval](arrays/count_subset_sums_interval.py) | O((n + 1) 2^ceil(n/2)) time, O(2^ceil(n/2)) space | [Explanation](notes/count_subset_sums_interval.md) |
| 482 | [Select a ranked subset sum with index multiplicities](arrays/kth_smallest_subset_sum.py) | O(n log(n + 1) + k log(k + 1)) heap operations, O(n + k) space | [Explanation](notes/kth_smallest_subset_sum.md) |
| 483 | [Count index subsets whose values are pairwise coprime](arrays/count_pairwise_coprime_subsets.py) | O(n squared) GCD operations plus O(2^n) mask operations, O(n + 2^n) space | [Explanation](notes/count_pairwise_coprime_subsets.md) |
| 484 | [Select minimum-cost indices hitting every fixed-width window](arrays/minimum_window_hitting_cost.py) | O(n) time, O(min(n, w)) auxiliary space | [Explanation](notes/minimum_window_hitting_cost.md) |
| 485 | [Maximize a subarray sum after removing every copy of one value](arrays/max_sum_after_value_removal.py) | O(n (u + 1)) expected time, O(u) space | [Explanation](notes/max_sum_after_value_removal.md) |
| 486 | [Match two array windows allowing one unequal position](arrays/longest_common_subarray_one_mismatch.py) | O(n m + n + m) time, O(m + 1) space | [Explanation](notes/longest_common_subarray_one_mismatch.md) |
