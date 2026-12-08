# Find Minimum in Rotated Sorted Array (distinct values)

## Problem
A sorted array of **distinct** integers was rotated at an unknown pivot. Return the minimum element. Required time: O(log n).

| Input | Output | Why |
|---|---|---|
| `[4, 5, 6, 7, 0, 1, 2]` | `0` | the pivot sits at index 4 |
| `[3, 4, 5, 1, 2]` | `1` | smallest value |
| `[1, 2, 3, 4, 5]` | `1` | not rotated, first element |

## Approaches
| | Brute force (linear scan) | Optimized (binary search) |
|---|---|---|
| Idea | Track the smallest value seen | If `nums[left] <= nums[right]` the range is sorted, so `nums[left]` is the min. Otherwise the sorted half cannot hold the min beyond its first element: record it and discard that half |
| Time | O(n) | O(log n) |
| Space | O(1) | O(1) |
| Method | `find_min_brute` | `find_min_optimized` |

`solution.py` uses the compact variant: compare `nums[mid]` with `nums[right]`. If `nums[mid] > nums[right]` the min is right of `mid` (`left = mid + 1`), else `mid` may be the min (`right = mid`). Stop when `left == right`.

## Dry run: `[4, 5, 6, 7, 0, 1, 2]`

| step | left | right | mid | nums[mid] vs nums[right] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 6 | 3 | 7 > 2 | left = 4 |
| 2 | 4 | 6 | 5 | 1 < 2 | right = 5 |
| 3 | 4 | 5 | 4 | 0 < 1 | right = 4 |
| 4 | 4 | 4 | | left == right | return `nums[4]` = 0 |

Answer: `0`.

## Bug review of `my_sol.py`
| Check | Result |
|---|---|
| Logic: sorted range → `nums[left]`; left half sorted → record `nums[left]`, go right; else record `nums[mid]`, go left | correct for distinct values |
| `findMinBruteForce(slef, arr)` | **Typo**: `slef` instead of `self`. Works only because it is the first parameter; fix the name |
| Empty array | returns `inf` instead of failing or a sentinel. Fine if the input is guaranteed non-empty |
| Duplicates (e.g. `[3, 3, 1, 3]`) | **Limitation**: `arr[left] <= arr[right]` is true with `left=right=3`, so it returns 3 instead of 1. Needs a `right -= 1` shrink step |
| Style: no trailing newline, camelCase names | cosmetic |

No logic bugs for distinct values. Fixed/restructured version: [solution.py](solution.py). Tests: [test_solution.py](test_solution.py).
