# Search in Rotated Sorted Array (distinct values)

## Problem
A sorted array of **distinct** integers was rotated at an unknown pivot. Given `nums` and a target `k`, return the index of `k`, or `-1` if absent. Required time: O(log n).

| Input | Output | Why |
|---|---|---|
| `[4, 5, 6, 7, 0, 1, 2], k=0` | `4` | 0 sits at index 4 |
| `[4, 5, 6, 7, 0, 1, 2], k=3` | `-1` | 3 is not present |
| `[1], k=0` | `-1` | single element, no match |

## Approaches
| | Brute force (linear scan) | Optimized (modified binary search) |
|---|---|---|
| Idea | Check every element | At each `mid`, one half is always sorted. Find it, test whether `k` lies inside it, and keep that half or discard it |
| Time | O(n) | O(log n) |
| Space | O(1) | O(1) |
| Method | `search_brute` | `search_optimized` |

Which half is sorted: if `nums[left] <= nums[mid]` the left half is sorted, otherwise the right half is.

## Dry run: `[4, 5, 6, 7, 0, 1, 2], k=0`

| step | left | right | mid | nums[mid] | sorted half | decision |
|---|---|---|---|---|---|---|
| 1 | 0 | 6 | 3 | 7 | left (4 <= 7) | 4 <= 0 < 7 false → left = 4 |
| 2 | 4 | 6 | 5 | 1 | left (0 <= 1) | 0 <= 0 < 1 true → right = 4 |
| 3 | 4 | 4 | 4 | 0 | | equals k → return 4 |

Answer: `4`.

## Bug review of `my_sol.py`
| Check | Result |
|---|---|
| Sorted-half test `nums[left] <= nums[mid]` (the `<=` handles `left == mid`) | correct |
| Range checks `nums[left] <= k < nums[mid]` and `nums[mid] < k <= nums[right]` (`mid` excluded since already compared) | correct |
| Empty array (`right = -1`, loop skipped) | returns -1, correct |
| Duplicates (e.g. `[1, 0, 1, 1, 1]`) | **Limitation**: `nums[left] == nums[mid]` no longer proves the left half is sorted, so the search can miss the target. Fine for this problem (distinct values); the duplicate variant needs a `left += 1, right -= 1` shrink step |

No real bugs for distinct values. Fixed/restructured version: [solution.py](solution.py). Tests: [test_solution.py](test_solution.py).
