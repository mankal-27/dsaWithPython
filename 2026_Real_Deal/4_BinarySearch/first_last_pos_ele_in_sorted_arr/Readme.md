# First and Last Position of Element in Sorted Array

## Problem
Given a sorted array `nums` (ascending, duplicates allowed) and an integer `target`, return `[first, last]`, the first and last indices where `target` occurs. If `target` is absent, return `[-1, -1]`.

| Input | Output | Why |
|---|---|---|
| `[5, 7, 7, 8, 8, 10], target=8` | `[3, 4]` | 8 sits at indices 3 and 4 |
| `[5, 7, 7, 8, 8, 10], target=6` | `[-1, -1]` | 6 is not present |
| `[], target=0` | `[-1, -1]` | empty array |
| `[2, 2, 3], target=2` | `[0, 1]` | duplicates at the left edge |

## Approaches
| | Brute force (linear scan) | Optimized (two binary searches) |
|---|---|---|
| Idea | Walk the array, remember the first hit and keep updating the last hit | `first = lower_bound(target)` (check it really equals target), `last = upper_bound(target) - 1` |
| Time | O(n) | O(log n) |
| Space | O(1) | O(1) |
| Method | `search_range_brute` | `search_range_optimized` |

Lower bound = first index with `nums[i] >= target`. Upper bound = first index with `nums[i] > target`. Everything in `[lower, upper)` equals `target`, so `last = upper - 1`.

## Dry run: `[5, 7, 7, 8, 8, 10], target=8`

Lower bound (`>= 8`):

| step | left | right | mid | nums[mid] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | 7 | 7 < 8 → left = 3 |
| 2 | 3 | 5 | 4 | 8 | 8 >= 8 → answer = 4, right = 3 |
| 3 | 3 | 3 | 3 | 8 | 8 >= 8 → answer = 3, right = 2 |
| end | | | | | return 3 |

Upper bound (`> 8`):

| step | left | right | mid | nums[mid] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | 7 | 7 <= 8 → left = 3 |
| 2 | 3 | 5 | 4 | 8 | 8 <= 8 → left = 5 |
| 3 | 5 | 5 | 5 | 10 | 10 > 8 → answer = 5, right = 4 |
| end | | | | | return 5 |

`first = 3`, `last = 5 - 1 = 4` → `[3, 4]`.

## Bug review of `my_sol.py`
| Check | Result |
|---|---|
| `lower_bound` | Correct (`low <= high`, `>=`, default `n`) |
| `first == len(nums) or nums[first] != target` guard | Correct, handles absent / empty |
| `upper_bound` loop condition | **BUG**: `while low < high` skips the final single-element window |
| `last = upper_bound(target) - 1` | Correct idea, wrong input due to the bug above |

Failing example: `nums=[2, 2, 3], target=2`. Window shrinks to `low=high=2` and exits without testing `nums[2]=3 > 2`, so `upper_bound` returns 3 and `last=2` (expected 1). It passes the LeetCode sample only by luck. Fix: `while low <= high`. Bug is commented in `my_sol.py`.

Fixed version: [solution.py](solution.py). Tests: [test_solution.py](test_solution.py).
