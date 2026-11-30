# Maximum Product Subarray

## Problem Statement

| Item | Detail |
|---|---|
| Input | Integer array `nums` (length ≥ 1; may contain negatives and zeros) |
| Output | Largest product of any **contiguous** non-empty subarray |
| Example 1 | `[2, 3, -2, 4]` → `6` (subarray `[2, 3]`) |
| Example 2 | `[-2, 0, -1]` → `0` |
| Example 3 | `[-2, 3, -4]` → `24` |
| Constraints | LeetCode 152 |

## Approaches

| | Brute Force | Optimized (Prefix/Suffix) |
|---|---|---|
| Idea | For every start index, extend the end and track the max running product | Scan from both ends keeping a running product; reset to 1 after hitting 0 |
| Time | O(n²) | O(n) |
| Space | O(1) | O(1) |
| Explanation | Checks all subarrays | In any zero-free segment, the best product is either the whole segment (even negatives) or a prefix/suffix that drops one negative (odd negatives), so a prefix scan and a suffix scan cover it |

## Dry Run (Optimized)

`nums = [2, 3, -2, 4]`

| i | nums[i] | prefix | nums[n-1-i] | suffix | best |
|---|---|---|---|---|---|
| 0 | 2 | 2 | 4 | 4 | 4 |
| 1 | 3 | 6 | -2 | -8 | 6 |
| 2 | -2 | -12 | 3 | -24 | 6 |
| 3 | 4 | -48 | 2 | -48 | 6 |

Result: **6**

## Bug Review of `my_sol.py`

| Area | Verdict | Notes |
|---|---|---|
| Core logic | Correct | Zero reset + prefix/suffix scan handles negatives and zeros |
| Empty list | Minor | `int(float('-inf'))` raises `OverflowError`; guard with `if not nums` |
| `int(ans)` | Style | Only needed because `ans` starts as a float; start with `nums[0]` |

## Complexity

| | Time | Space |
|---|---|---|
| Brute force | O(n²) | O(1) |
| Prefix/Suffix | O(n) | O(1) |
