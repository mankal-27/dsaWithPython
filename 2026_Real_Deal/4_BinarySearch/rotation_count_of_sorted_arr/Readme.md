# Rotation Count of a Sorted Array (distinct values)

## Problem
An ascending array of **distinct** integers was rotated right `k` times. Return `k`, i.e. the index of the minimum element. Required time: O(log n).

| Input | Output | Why |
|---|---|---|
| `[4, 5, 6, 7, 0, 1, 2]` | `4` | min `0` sits at index 4 |
| `[3, 4, 5, 1, 2]` | `3` | min `1` sits at index 3 |
| `[1, 2, 3, 4, 5]` | `0` | not rotated |

## Approaches
| | Brute force (linear scan) | Optimized (binary search) |
|---|---|---|
| Idea | Track the smallest value and its index | Same as "find min", but return the index. If `nums[mid] > nums[right]` the min is right of `mid` (`left = mid + 1`), else `mid` may be the min (`right = mid`). Stop when `left == right` |
| Time | O(n) | O(log n) |
| Space | O(1) | O(1) |
| Method | `find_rotation_count_brute` | `find_rotation_count_optimized` |

## Dry run: `[4, 5, 6, 7, 0, 1, 2]`

| step | left | right | mid | nums[mid] vs nums[right] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 6 | 3 | 7 > 2 | left = 4 |
| 2 | 4 | 6 | 5 | 1 < 2 | right = 5 |
| 3 | 4 | 5 | 4 | 0 < 1 | right = 4 |
| 4 | 4 | 4 | | left == right | return `4` |

Answer: `4`.

## Bug review of `my_sol.py`
| Check | Result |
|---|---|
| Logic: sorted range → min at `left`; left half sorted → record `left`, go right; else record `mid`, go left | correct for distinct values |
| Brute force | correct; strict `<` returns the first min index |
| Duplicates (e.g. `[2, 2, 2, 0, 2]`) | **Limitation**: `nums[left] <= nums[right]` is true (2 <= 2), so it returns index 0 instead of 3. Rotation count is ambiguous with duplicates anyway |
| Empty array | returns `0` (reasonable) |
| Style: `min_val` tracking is redundant | the final answer only needs the index; cosmetic |

No logic bugs for distinct values. Restructured version: [solution.py](solution.py). Tests: [test_solution.py](test_solution.py).
