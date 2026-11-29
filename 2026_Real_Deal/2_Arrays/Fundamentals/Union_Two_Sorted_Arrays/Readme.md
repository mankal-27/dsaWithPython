# Union of Two Sorted Arrays

## Problem Statement

| Item | Detail |
|---|---|
| Input | Two sorted arrays `nums1` (size `n`) and `nums2` (size `m`), may contain duplicates |
| Output | Sorted array of the **distinct** elements present in either array |
| Example 1 | `[1, 2, 3, 4, 5], [1, 2, 3, 6, 7]` → `[1, 2, 3, 4, 5, 6, 7]` |
| Example 2 | `[1, 1, 2], [2, 2, 3]` → `[1, 2, 3]` |
| Example 3 | `[], [4, 5]` → `[4, 5]` |
| Constraints | Either array may be empty; both are already sorted |

## Approaches

| | Brute Force | Optimized |
|---|---|---|
| Idea | Throw both arrays into a set, then sort | Two pointers: always take the smaller head, append only if it differs from the last appended value |
| Time | O((n + m) log(n + m)) | O(n + m) |
| Space | O(n + m) | O(1) extra (output excluded) |
| Explanation | Simple, ignores that inputs are sorted | Uses the sorted order, so no sorting or set needed |

## Dry Run (Optimized)

`nums1 = [1, 1, 2]`, `nums2 = [2, 3]`

| Step | i, j | Picked | union after step |
|---|---|---|---|
| 1 | 0, 0 | `1` (nums1) | `[1]` |
| 2 | 1, 0 | `1` duplicate, skipped | `[1]` |
| 3 | 2, 0 | `2` (nums1, `<=`) | `[1, 2]` |
| 4 | 3, 0 | nums1 exhausted, `2` (nums2) duplicate | `[1, 2]` |
| 5 | 3, 1 | `3` (nums2) | `[1, 2, 3]` |

## Complexity

| | Best | Average | Worst |
|---|---|---|---|
| Brute force time | O((n + m) log(n + m)) | O((n + m) log(n + m)) | O((n + m) log(n + m)) |
| Optimized time | O(n + m) | O(n + m) | O(n + m) |
| Brute force space | O(n + m) | O(n + m) | O(n + m) |
| Optimized space | O(1) | O(1) | O(1) |

## Bug Review of `my_sol.py`

| # | Finding | Detail |
|---|---|---|
| 1 | No correctness bug | Merge + dedupe against `res[-1]` and the tail loop are correct, including empty inputs |
| 2 | Redundant sorting | `sorted(nums1)` / `sorted(nums2)` costs O(n log n) although inputs are already sorted; drop it to get true O(n + m) |
| 3 | Naming | `unionArray` is actually the optimized merge and `unionArrayOptimized` is the set brute force; names are swapped |
| 4 | Extra copies | `a[i:] + b[j:]` builds a temporary list; the single-loop merge in `solution.py` avoids it |

Fixed version with brute force + optimized: [solution.py](solution.py)
