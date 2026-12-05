# Lower Bound

## Problem
Given a sorted array `nums` (ascending, duplicates allowed) and an integer `x`, return the smallest index `i` with `nums[i] >= x`. If no such index exists, return `len(nums)`.

| Input | Output | Why |
|---|---|---|
| `[1, 2, 8, 10, 11, 12, 19], x=9` | `3` | `nums[3]=10` is the first value >= 9 |
| `[1, 2, 8, 10, 11, 12, 19], x=20` | `7` | all values < 20, so `n` |
| `[1, 2, 2, 2, 3], x=2` | `1` | first of the duplicates |
| `[5], x=3` | `0` | single element already >= x |

## Approaches
| | Brute force (linear scan) | Optimized (binary search) |
|---|---|---|
| Idea | Return the first index whose value is >= x | If `nums[mid] >= x`, record `mid` as answer and search left; else search right |
| Time | O(n) | O(log n) |
| Space | O(1) | O(1) |
| Method | `lower_bound_brute` | `lower_bound_optimized` |

`answer` starts at `n` so "no element >= x" falls out naturally.

## Dry run: `[1, 2, 8, 10, 11, 12, 19], x=9`

| step | left | right | mid | nums[mid] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 6 | 3 | 10 | 10 >= 9 → answer = 3, right = 2 |
| 2 | 0 | 2 | 1 | 2 | 2 < 9 → left = 2 |
| 3 | 2 | 2 | 2 | 8 | 8 < 9 → left = 3 |
| end | 3 | 2 | | | left > right → return 3 |

Answer: `3`.

## Bug review of `my_sol.py`
| Issue | Detail | Fix |
|---|---|---|
| Loop condition | `while low < high` skips the last one-element window | use `while low <= high` |
| Failing example 1 | `[5], x=3` returns `1` (expected `0`) | same fix |
| Failing example 2 | `[1, 3], x=3` returns `2` (expected `1`) | same fix |
| Style | `high = len(nums) - 1` repeats `n`; `while(...)` parentheses | tidied in `solution.py` |

The approach (record candidate, shrink right) is correct; only the boundary is off.

Fixed version: [solution.py](solution.py). Tests: [test_solution.py](test_solution.py).
