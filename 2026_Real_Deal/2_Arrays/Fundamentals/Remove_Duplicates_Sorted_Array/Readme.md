# Remove Duplicates From Sorted Array

## Problem Statement

Given an integer array `nums` sorted in non-decreasing order, remove all duplicates in-place so that each unique element appears only once. Return the number of unique elements `k`.

- Change `nums` so the first `k` elements hold the unique values in their original order.
- The remaining elements, and the size of the array, do not matter for correctness.
- The driver code checks only the first `k` elements of the modified array.
- Non-decreasing means every element to the right is equal to or greater than the one before it.

| Item | Detail |
|---|---|
| Input | A sorted array `nums` of `n` integers (non-decreasing) |
| Output | `k`, the number of unique values; the first `k` elements of `nums` hold them in order (in place) |
| Example 1 | `[1, 1, 2]` → `k = 2`, `nums = [1, 2, _]` |
| Example 2 | `[0, 0, 1, 1, 1, 2, 2, 3, 3, 4]` → `k = 5`, `nums = [0, 1, 2, 3, 4, ...]` |
| Example 3 | `[]` → `k = 0` |
| Constraints | Array may be empty; elements after `k` don't matter |

## Approaches

| | Brute Force | Optimized |
|---|---|---|
| Idea | Collect unique values in a set + list, copy them back to the front | Two pointers: `last_unique_index` and scan `i`; when `nums[i]` differs, advance and write |
| Time | O(n) | O(n) |
| Space | O(n) | O(1) |
| Explanation | Simple, uses extra memory (works even if unsorted) | Uses sortedness: duplicates are adjacent, so comparing to the last unique is enough |

## Dry Run (Optimized)

`nums = [0, 0, 1, 1, 2]`

| Step | i | nums[i] | Action | last_unique_index | nums |
|---|---|---|---|---|---|
| 1 | 1 | 0 | equal, skip | 0 | `[0, 0, 1, 1, 2]` |
| 2 | 2 | 1 | `last=1`, `nums[1] = 1` | 1 | `[0, 1, 1, 1, 2]` |
| 3 | 3 | 1 | equal, skip | 1 | `[0, 1, 1, 1, 2]` |
| 4 | 4 | 2 | `last=2`, `nums[2] = 2` | 2 | `[0, 1, 2, 1, 2]` |
| 5 | end | | return `last + 1` | 2 | k = 3 |

## Complexity

| | Best | Average | Worst |
|---|---|---|---|
| Brute force time | O(n) | O(n) | O(n) |
| Optimized time | O(n) | O(n) | O(n) |
| Brute force space | O(1) (all equal) | O(n) | O(n) |
| Optimized space | O(1) | O(1) | O(1) |

## Bug Review of `my_sol.py`

| # | Finding | Detail |
|---|---|---|
| 1 | Write before increment | `nums[firstIndex] = nums[i]` overwrites the last unique value instead of the next slot; increment first, then write. E.g. `[1,1,2]` gives `[2,1,2]` |
| 2 | Empty array | Returns `1` for `[]`; should be `0`, add an early return |
| 3 | Approach | Two-pointer idea is right; only the order of increment/write is wrong |

Fixed version with brute force + optimized: [solution.py](solution.py)
