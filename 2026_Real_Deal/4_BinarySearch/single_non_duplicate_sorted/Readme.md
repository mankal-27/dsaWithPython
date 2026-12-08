# Single Non-Duplicate in Sorted Array

## Problem
Sorted array where every element appears exactly twice except one, which appears once. Return that element.

| Input | Output | Why |
|---|---|---|
| `[1,1,2,3,3,4,4,8,8]` | `2` | only 2 has no pair |
| `[3,3,7,7,10,11,11]` | `10` | only 10 has no pair |
| `[5]` | `5` | single element |
| `[]` | `-1` | empty (guarded) |

## Approaches
| | Brute force | Optimized (binary search on pairs) |
|---|---|---|
| Idea | Walk pairs `(0,1),(2,3)...`; first pair with unequal values exposes the single (else last element) | Before the single, pairs start at even index. Take `mid` to its even index: `nums[mid]==nums[mid+1]` → single is right (`left=mid+2`), else left (`right=mid`) |
| Time | O(n) | O(log n) |
| Space | O(1) | O(1) |
| Method | `single_non_duplicate_brute` | `single_non_duplicate_optimized` |

## Dry run: `[1,1,2,3,3,4,4,8,8]`
| step | left | right | mid (even-adjusted) | compare | decision |
|---|---|---|---|---|---|
| 1 | 0 | 8 | 4 | nums[4]=3 vs nums[5]=4 | differ → right = 4 |
| 2 | 0 | 4 | 2 | nums[2]=2 vs nums[3]=3 | differ → right = 2 |
| 3 | 0 | 2 | 1 → 0 | nums[0]=1 vs nums[1]=1 | equal → left = 2 |
| end | 2 | 2 | | | answer `nums[2] = 2` |

## Bug review of `my_sol.py`
| Issue | Detail |
|---|---|
| Empty list | `nums[low]` with `low = 0` raises `IndexError`; fixed with a guard in `solution.py` |
| Core logic | Correct for valid input; even-index adjustment and `mid+1` access are safe since `mid < right` |
