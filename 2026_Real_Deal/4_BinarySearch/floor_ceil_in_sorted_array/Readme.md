# Floor and Ceil in Sorted Array

## Problem
Given a sorted array `nums` and an integer `x`, return `(floor, ceil)`.
- floor = largest element `<= x`, or `-1` if none
- ceil = smallest element `>= x`, or `-1` if none

| Input | Output | Why |
|---|---|---|
| `[3, 4, 4, 7, 8, 10], x=5` | `(4, 7)` | 4 is the largest <= 5, 7 the smallest >= 5 |
| `[3, 4, 4, 7, 8, 10], x=4` | `(4, 4)` | x is present, so both equal x |
| `[3, 4, 4, 7, 8, 10], x=2` | `(-1, 3)` | nothing <= 2 |
| `[3, 4, 4, 7, 8, 10], x=11` | `(10, -1)` | nothing >= 11 |

## Approaches
| | Brute force (linear scan) | Optimized (binary search) |
|---|---|---|
| Idea | Scan once; keep last value <= x and first value >= x | Floor: if `nums[mid] <= x` record it, go right, else go left. Ceil: if `nums[mid] >= x` record it, go left, else go right |
| Time | O(n) | O(log n) |
| Space | O(1) | O(1) |
| Method | `get_floor_and_ceil_brute` | `get_floor_and_ceil_optimized` |

Floor is "last index with value <= x" (upper bound minus 1); ceil is "first index with value >= x" (lower bound). `-1` is the default answer when no candidate is recorded.

## Dry run: `[3, 4, 4, 7, 8, 10], x=5`

Floor search:

| step | left | right | mid | nums[mid] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | 4 | 4 <= 5 → floor = 4, left = 3 |
| 2 | 3 | 5 | 4 | 8 | 8 > 5 → right = 3 |
| 3 | 3 | 3 | 3 | 7 | 7 > 5 → right = 2 |
| end | 3 | 2 | | | return 4 |

Ceil search:

| step | left | right | mid | nums[mid] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | 4 | 4 < 5 → left = 3 |
| 2 | 3 | 5 | 4 | 8 | 8 >= 5 → ceil = 8, right = 3 |
| 3 | 3 | 3 | 3 | 7 | 7 >= 5 → ceil = 7, right = 2 |
| end | 3 | 2 | | | return 7 |

Answer: `(4, 7)`.

## Bug review of `my_sol.py`
| Check | Result |
|---|---|
| Binary search logic (floor and ceil) | correct |
| `ans = -1` defaults | correct |
| Helpers declared `def find_floor(self, arr, target)` | **BUG**: nested functions are not methods, so `self` is a required positional arg. The calls `find_floor(nums, x)` raise `TypeError: missing 1 required positional argument` |

Fix: remove `self` from the helpers (or make them real methods and call `self.find_floor(...)`). A comment marking the bug was added to `my_sol.py`.

Fixed version: [solution.py](solution.py). Tests: [test_solution.py](test_solution.py).
