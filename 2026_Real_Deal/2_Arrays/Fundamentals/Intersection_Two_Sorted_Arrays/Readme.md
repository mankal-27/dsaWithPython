# Intersection of Two Sorted Arrays

## Problem Statement

| Item | Detail |
|---|---|
| Input | Two sorted arrays `nums1` (size `n`) and `nums2` (size `m`), may contain duplicates |
| Output | Sorted array of elements common to both; a value appears `min(count in nums1, count in nums2)` times |
| Example 1 | `[1, 2, 2, 3, 5], [2, 2, 4, 5]` → `[2, 2, 5]` |
| Example 2 | `[1, 2, 3], [4, 5]` → `[]` |
| Example 3 | `[], [1, 2]` → `[]` |
| Constraints | Either array may be empty; both are already sorted |

## Approaches

| | Brute Force | Optimized |
|---|---|---|
| Idea | For each element of `nums1`, scan `nums2` for an unused equal element and mark it used | Two pointers: advance the smaller head; on equality take it and advance both |
| Time | O(n * m) | O(n + m) |
| Space | O(m) for the `used` flags | O(1) extra (output excluded) |
| Explanation | Ignores sorted order; the `used` flags stop one element of `nums2` matching twice | Sorted order guarantees a smaller head can never match anything further in the other array |

## Dry Run (Optimized)

`nums1 = [1, 2, 2, 3, 5]`, `nums2 = [2, 2, 4, 5]`

| Step | i, j | Compare | Action | result |
|---|---|---|---|---|
| 1 | 0, 0 | `1 < 2` | i++ | `[]` |
| 2 | 1, 0 | `2 == 2` | take, i++, j++ | `[2]` |
| 3 | 2, 1 | `2 == 2` | take, i++, j++ | `[2, 2]` |
| 4 | 3, 2 | `3 < 4` | i++ | `[2, 2]` |
| 5 | 4, 2 | `5 > 4` | j++ | `[2, 2]` |
| 6 | 4, 3 | `5 == 5` | take, i++, j++ | `[2, 2, 5]` |
| 7 | 5, 4 | i out of range | stop | `[2, 2, 5]` |

## Complexity

| | Best | Average | Worst |
|---|---|---|---|
| Brute force time | O(n) | O(n * m) | O(n * m) |
| Optimized time | O(n + m) | O(n + m) | O(n + m) |
| Brute force space | O(m) | O(m) | O(m) |
| Optimized space | O(1) | O(1) | O(1) |

## Bug Review of `my_sol.py`

| # | Finding | Detail |
|---|---|---|
| 1 | No correctness bug | Pointer logic is correct, handles empty inputs and duplicates (multiset intersection) |
| 2 | Naming | Method `intesectionArray` and folder name had a typo (`intesection`) |
| 3 | Behaviour note | Duplicates are kept (`[2,2]`). If the problem wants **distinct** common values, skip a value equal to `res[-1]` before appending |
| 4 | Minor | No type hints or docstring; no brute force to cross-check against |

Fixed version with brute force + optimized: [solution.py](solution.py)
