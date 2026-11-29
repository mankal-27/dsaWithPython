# Four Sum

## Problem Statement

| Item | Detail |
|---|---|
| Input | Integer array `nums`, integer `target` |
| Output | All unique quadruplets `[a, b, c, d]` (distinct indices) with `a + b + c + d == target` |
| Example 1 | `[1,0,-1,0,-2,2]`, target `0` → `[[-2,-1,1,2],[-2,0,0,2],[-1,0,0,1]]` |
| Example 2 | `[2,2,2,2,2]`, target `8` → `[[2,2,2,2]]` |
| Constraint | No duplicate quadruplets (order irrelevant) |

## Approaches

| | Brute Force | Optimized (Sort + Two Pointers) |
|---|---|---|
| Idea | Check all i<j<k<m; store sorted tuple in a set to dedupe | Sort; fix `i` and `j`; move `left`/`right` toward each other to hit `target - nums[i] - nums[j]` |
| Time | O(n⁴) | O(n³) |
| Space | O(k) for set of answers | O(1) extra (besides output / sort) |
| Explanation | Simple, too slow for n ≈ 200 | Sum too small → `left++`; too big → `right--`; skip equal neighbours at all four positions |

## Dry Run (Optimized)

`nums = [1,0,-1,0,-2,2]`, target 0 → sorted `[-2,-1,0,0,1,2]`

| i | j | left, right | total | Action |
|---|---|---|---|---|
| -2 | -1 | 2, 5 (0, 2) | -1 | <0 → left++ |
| -2 | -1 | 3, 5 (0, 2) | -1 | <0 → left++ |
| -2 | -1 | 4, 5 (1, 2) | 0 | add `[-2,-1,1,2]`, pointers cross |
| -2 | 0 | 3, 5 (0, 2) | 0 | add `[-2,0,0,2]`, pointers cross |
| -1 | 0 | 3, 4 (0, 1) | 0 | add `[-1,0,0,1]` |
| others | – | – | – | duplicates skipped / no match |

Result: `[[-2,-1,1,2],[-2,0,0,2],[-1,0,0,1]]`

## Complexity

| | Best | Average | Worst |
|---|---|---|---|
| Brute time | O(n⁴) | O(n⁴) | O(n⁴) |
| Optimized time | O(n³) | O(n³) | O(n³) |
| Brute space | O(1) | O(k) | O(k) |
| Optimized space | O(1) | O(1) | O(1) (+ sort/output) |

## Bug Review of `my_sol.py`

| # | Finding | Detail |
|---|---|---|
| 1 | No correctness bugs | Skips on `i`, `j`, `left`, `right` are correct; loop bounds `n-3` / `n-2` are right. |
| 2 | Doesn't mutate input | Uses `sorted(...)` copy. Good. |
| 3 | Minor: no pruning | Could `break` early when the smallest/largest possible sums can't reach `target`; speed-up only. |

Fixed + restructured version (brute + optimized): [solution.py](solution.py)
