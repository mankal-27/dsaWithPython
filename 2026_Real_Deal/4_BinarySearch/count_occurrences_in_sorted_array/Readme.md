# Count Occurrences in a Sorted Array

## Problem
Given a sorted array `nums` (may have duplicates) and a target `x`, return how many times `x` appears.

| Input | Output | Why |
|---|---|---|
| `[5, 7, 7, 8, 8, 10], x=8` | `2` | 8 sits at indices 3 and 4 |
| `[5, 7, 7, 8, 8, 10], x=6` | `0` | 6 is not present |
| `[2, 2, 2, 2], x=2` | `4` | whole array is x |
| `[], x=1` | `0` | empty array |

## Approaches
| | Brute force (linear scan) | Optimized (first + last binary search) |
|---|---|---|
| Idea | Scan once, increment a counter on every match | Find first index of `x` (go left on match) and last index (go right on match); answer = `last - first + 1` |
| Time | O(n) | O(log n) |
| Space | O(1) | O(1) |
| Method | `count_occurrences_brute` | `count_occurrences_optimized` |

If the first search returns `-1`, return `0` and skip the second search.

## Dry run: `[5, 7, 7, 8, 8, 10], x=8`

Find first:

| step | left | right | mid | nums[mid] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | 7 | 7 < 8 → left = 3 |
| 2 | 3 | 5 | 4 | 8 | match → first = 4, right = 3 |
| 3 | 3 | 3 | 3 | 8 | match → first = 3, right = 2 |
| end | 3 | 2 | | | first = 3 |

Find last:

| step | left | right | mid | nums[mid] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | 7 | 7 < 8 → left = 3 |
| 2 | 3 | 5 | 4 | 8 | match → last = 4, left = 5 |
| 3 | 5 | 5 | 5 | 10 | 10 > 8 → right = 4 |
| end | 5 | 4 | | | last = 4 |

Answer: `4 - 3 + 1 = 2`.

## Bug review of `my_sol.py`
| Check | Result |
|---|---|
| Binary search logic (both helpers) | correct |
| Helpers declared `def first_post(self, nums, x)` / `def last_pos(self, nums, x)` inside the method | **BUG 1**: nested functions are not methods, so `self` is a required positional arg. `first_post(arr, target)` raises `TypeError` |
| Method name `countOccurances` | Typo (nit): `Occurrences`; also not snake_case like the rest of the repo |

Fixed version: [solution.py](solution.py). Tests: [test_solution.py](test_solution.py).
