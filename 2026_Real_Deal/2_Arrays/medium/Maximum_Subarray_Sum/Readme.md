# Maximum Subarray Sum (Kadane's Algorithm)

## Problem Statement

| Item | Detail |
|---|---|
| Input | Integer array `nums` (length ≥ 1) |
| Output | Largest sum of any **contiguous** non-empty subarray |
| Example 1 | `[-2, 1, -3, 4, -1, 2, 1, -5, 4]` → `6` (subarray `[4, -1, 2, 1]`) |
| Example 2 | `[1]` → `1` |
| Example 3 | `[-3, -1, -2]` → `-1` |
| Constraints | LeetCode 53 |

## Approaches

| | Brute Force | Optimized (Kadane) |
|---|---|---|
| Idea | For every start index, extend the end and track the max running sum | Keep a running sum; if it goes negative, reset to 0 (a negative prefix never helps) |
| Time | O(n²) | O(n) |
| Space | O(1) | O(1) |
| Explanation | Checks all subarrays | Update the best **before** resetting, so all-negative arrays work |

## Dry Run (Kadane)

`nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]`

| Num | Running | Best | Note |
|---|---|---|---|
| -2 | -2 | -2 | best updated, then running reset to 0 |
| 1 | 1 | 1 | |
| -3 | -2 | 1 | reset to 0 |
| 4 | 4 | 4 | |
| -1 | 3 | 4 | |
| 2 | 5 | 5 | |
| 1 | 6 | 6 | |
| -5 | 1 | 6 | |
| 4 | 5 | 6 | |

Result: **6**

## Bug Review of `my_sol.py`

| Area | Verdict | Notes |
|---|---|---|
| Core logic | Correct | Best is updated before the reset, so all-negative inputs return the max element |
| Empty list | Minor | Returns `0`, which is indistinguishable from a real sum of 0; fine since n ≥ 1 is guaranteed |

## Complexity

| | Time | Space |
|---|---|---|
| Brute force | O(n²) | O(1) |
| Kadane | O(n) | O(1) |
