# Binary Search

## Problem
Given an array `nums` sorted in ascending order (distinct values) and an integer `target`, return the index of `target`, or `-1` if it is not present. Required: O(log n).

| Input | Output | Why |
|---|---|---|
| `[-1, 0, 3, 5, 9, 12], target=9` | `4` | `nums[4] == 9` |
| `[-1, 0, 3, 5, 9, 12], target=2` | `-1` | 2 is not in the array |
| `[5], target=5` | `0` | single element |

## Approaches
| | Brute force (linear scan) | Optimized (binary search) |
|---|---|---|
| Idea | Check every element from left to right | Compare with the middle; the sorted order lets you discard half the range each step |
| Time | O(n) | O(log n) |
| Space | O(1) | O(1) |
| Method | `search_brute` | `search_optimized` |

Why `mid = left + (right - left) // 2`: same value as `(left + right) // 2` but cannot overflow in fixed-width languages.

## Dry run: `[-1, 0, 3, 5, 9, 12], target=9`

| step | left | right | mid | nums[mid] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | 3 | 3 < 9 → left = 3 |
| 2 | 3 | 5 | 4 | 9 | found → return 4 |

Answer: `4`.

## Bug review of `my_sol.py`
| Issue | Detail | Fix |
|---|---|---|
| Logic | No bugs found. `left <= right` handles one-element windows, `mid±1` guarantees progress, empty array returns `-1` | none needed |
| Style | No brute force, method name only | Restructured in `solution.py` |

Fixed/restructured version: [solution.py](solution.py). Tests: [test_solution.py](test_solution.py).
