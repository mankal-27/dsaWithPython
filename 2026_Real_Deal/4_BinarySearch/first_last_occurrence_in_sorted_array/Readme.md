# First and Last Occurrence in Sorted Array

## Problem
Given a sorted array `nums` (may have duplicates) and a target `x`, return `(first_index, last_index)` of `x`, or `(-1, -1)` if `x` is absent.

| Input | Output | Why |
|---|---|---|
| `[5, 7, 7, 8, 8, 10], x=8` | `(3, 4)` | 8 sits at indices 3 and 4 |
| `[5, 7, 7, 8, 8, 10], x=6` | `(-1, -1)` | 6 is not present |
| `[2, 2, 2, 2], x=2` | `(0, 3)` | whole array is x |
| `[], x=1` | `(-1, -1)` | empty array |

## Approaches
| | Brute force (linear scan) | Optimized (two binary searches) |
|---|---|---|
| Idea | Scan once; record the first match, keep updating last on every match | Find first: on match record `mid`, go left. Find last: on match record `mid`, go right |
| Time | O(n) | O(log n) |
| Space | O(1) | O(1) |
| Method | `search_range_brute` | `search_range_optimized` |

If the first search returns `-1`, skip the second search.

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

Answer: `(3, 4)`.

## Bug review of `my_sol.py`
| Check | Result |
|---|---|
| `_find_first` logic | correct |
| Helpers declared `def _find_first(self, nums, x)` inside the method | **BUG 1**: nested functions are not methods, so `self` is a required positional arg. `_find_first(nums, x)` raises `TypeError` |
| `_find_last` match branch uses `left = left + 1` | **BUG 2**: should be `left = mid + 1`. Still correct but degrades to O(n) (e.g. `[2,2,2,2]`) |
| Return type | **BUG 3**: annotated `tuple[int, int]` but returns a list |

Fixed version: [solution.py](solution.py). Tests: [test_solution.py](test_solution.py).
