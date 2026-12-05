# Upper Bound

## Problem
Given a sorted array `nums` (ascending, duplicates allowed) and an integer `x`, return the smallest index `i` with `nums[i] > x`. If no such index exists, return `len(nums)`.

| Input | Output | Why |
|---|---|---|
| `[1, 2, 8, 10, 11, 12, 19], x=9` | `3` | `nums[3]=10` is the first value > 9 |
| `[1, 2, 8, 10, 11, 12, 19], x=19` | `7` | nothing is > 19, so `n` |
| `[1, 2, 2, 2, 3], x=2` | `4` | skips all duplicates of 2 (differs from lower bound, which gives 1) |
| `[5], x=5` | `1` | 5 is not > 5 |

## Approaches
| | Brute force (linear scan) | Optimized (binary search) |
|---|---|---|
| Idea | Return the first index whose value is > x | If `nums[mid] > x`, record `mid` as answer and search left; else search right |
| Time | O(n) | O(log n) |
| Space | O(1) | O(1) |
| Method | `upper_bound_brute` | `upper_bound_optimized` |

`answer` starts at `n` so "no element > x" falls out naturally. Only difference from lower bound: `>` instead of `>=`.

## Dry run: `[1, 2, 8, 10, 11, 12, 19], x=9`

| step | left | right | mid | nums[mid] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 6 | 3 | 10 | 10 > 9 → answer = 3, right = 2 |
| 2 | 0 | 2 | 1 | 2 | 2 <= 9 → left = 2 |
| 3 | 2 | 2 | 2 | 8 | 8 <= 9 → left = 3 |
| end | 3 | 2 | | | left > right → return 3 |

Answer: `3`.

## Bug review of `my_sol.py`
| Check | Result |
|---|---|
| Loop condition `low <= high` | Correct, handles single-element window |
| `>` comparison | Correct for upper bound |
| Default `ans = n` | Correct for "nothing > x" and empty array |
| `mid = low + (high - low) // 2` | Correct, overflow-safe style |
| Brute force | Correct |

No bugs found. Only style nits: `high = len(nums) - 1` could reuse `n`, and `while(...)` / `if(...)` parentheses are unneeded. Tidied in `solution.py`.

Fixed/tidied version: [solution.py](solution.py). Tests: [test_solution.py](test_solution.py).
