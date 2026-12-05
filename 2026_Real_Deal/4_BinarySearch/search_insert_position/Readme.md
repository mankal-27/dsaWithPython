# Search Insert Position

## Problem
Given a sorted array `nums` (ascending, distinct or with duplicates) and an integer `target`, return the index where `target` is found, or the index where it would be inserted to keep the array sorted.

| Input | Output | Why |
|---|---|---|
| `[1, 3, 5, 6], target=5` | `2` | found at index 2 |
| `[1, 3, 5, 6], target=2` | `1` | would go between 1 and 3 |
| `[1, 3, 5, 6], target=7` | `4` | larger than all, goes at the end |
| `[1, 3, 5, 6], target=0` | `0` | smaller than all, goes at the front |

This is exactly lower bound: the first index with `nums[i] >= target`, or `n` if none.

## Approaches
| | Brute force (linear scan) | Optimized (binary search) |
|---|---|---|
| Idea | Return the first index whose value is >= target | If `nums[mid] >= target`, record `mid` and search left; else search right |
| Time | O(n) | O(log n) |
| Space | O(1) | O(1) |
| Method | `search_insert_brute` | `search_insert_optimized` |

`answer` starts at `n` so "insert at the end" falls out naturally.

## Dry run: `[1, 3, 5, 6], target=2`

| step | left | right | mid | nums[mid] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 3 | 1 | 3 | 3 >= 2 → answer = 1, right = 0 |
| 2 | 0 | 0 | 0 | 1 | 1 < 2 → left = 1 |
| end | 1 | 0 | | | left > right → return 1 |

Answer: `1`.

## Bug review of `my_sol.py`
| Check | Result |
|---|---|
| Loop condition `low <= high` | correct, handles one-element window |
| `ans = len(nums)` default | correct, covers target > all and empty array |
| `mid = low + (high - low) // 2` | correct, no overflow |
| Edge cases (`[]`, `[1]` with target 0/1/2, duplicates) | all pass |

No bugs found. `solution.py` only renames variables and adds a brute-force method.

Fixed version: [solution.py](solution.py). Tests: [test_solution.py](test_solution.py).
