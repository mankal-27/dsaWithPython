# Search in Rotated Sorted Array II (with duplicates)

## Problem
Given a rotated sorted array `nums` that **may contain duplicates** and a target `k`, return `True` if `k` exists, else `False`.

| Input | Output | Why |
|---|---|---|
| `[2, 5, 6, 0, 0, 1, 2], k=0` | `True` | 0 at indices 3, 4 |
| `[2, 5, 6, 0, 0, 1, 2], k=3` | `False` | 3 absent |
| `[1, 0, 1, 1, 1], k=0` | `True` | hidden among 1s |
| `[], k=1` | `False` | empty |

## Approaches
| | Brute force | Optimized (modified binary search) |
|---|---|---|
| Idea | Scan every element | If `nums[mid]==k` return. If `left==mid==right`, can't tell the sorted half, so `left++, right--`. Else find the sorted half and check whether `k` lies in it; keep that half or discard it |
| Time | O(n) | O(log n) average, O(n) worst (all equal) |
| Space | O(1) | O(1) |
| Method | `search_brute` | `search_optimized` |

## Dry run: `[1, 0, 1, 1, 1], k=0`
| step | left | right | mid | nums[mid] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 4 | 2 | 1 | left=mid=right=1 → left=1, right=3 |
| 2 | 1 | 3 | 2 | 1 | left half sorted (`0 <= 1`) and `0 <= 0 < 1` → right=1 |
| 3 | 1 | 1 | 1 | 0 | match → `True` |

## Bug review of `my_sol.py`
| Check | Result |
|---|---|
| Duplicate trim `left==mid==right` | correct, safe since `nums[mid] != k` already |
| Sorted-half checks (`<=` / `<`) | correct, boundary of `mid` excluded since already tested |
| Empty array | returns `False` correctly |
| Randomized check vs `k in arr` | passes |

**No bugs found.** Only note: worst case is O(n) due to duplicates (unavoidable). Fixed/cleaned version: [solution.py](solution.py). Tests: [test_solution.py](test_solution.py).
