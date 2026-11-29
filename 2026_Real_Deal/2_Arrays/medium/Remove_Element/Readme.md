# Remove Element

## Problem Statement

| Item | Detail |
|---|---|
| Input | Integer array `nums` and an integer `val` |
| Task | Remove all occurrences of `val` **in-place** |
| Output | `k` = number of elements not equal to `val`; the first `k` slots of `nums` must hold those elements (any order) |
| Example 1 | `nums = [3,2,2,3], val = 3` → `k = 2`, `nums[:2] = [2,2]` |
| Example 2 | `nums = [0,1,2,2,3,0,4,2], val = 2` → `k = 5`, `nums[:5] = [0,1,3,0,4]` |

## Approaches

| | Brute Force (Extra List) | Optimized (Two Pointers) |
|---|---|---|
| Idea | Collect every element `!= val` in a new list, copy it back to the front of `nums` | Scan with `read_idx`; copy each non-`val` element to `nums[write_idx]` and advance `write_idx` |
| Time | O(n) | O(n) |
| Space | O(n) | O(1) |
| Explanation | Simple, but breaks the in-place requirement by using extra memory | `write_idx <= read_idx` always, so we never overwrite an unread element |

## Dry Run (Optimized)

`nums = [3, 2, 2, 3], val = 3`

| read_idx | nums[read_idx] | Keep? | write_idx (after) | nums |
|---|---|---|---|---|
| 0 | 3 | no | 0 | [3, 2, 2, 3] |
| 1 | 2 | yes | 1 | [2, 2, 2, 3] |
| 2 | 2 | yes | 2 | [2, 2, 2, 3] |
| 3 | 3 | no | 2 | [2, 2, 2, 3] |

Return **k = 2**, `nums[:2] = [2, 2]`.

## Bug Review of `my_sol.py`

| Check | Verdict | Notes |
|---|---|---|
| Empty list | OK | Loop skipped, returns 0 |
| All equal to `val` | OK | `k` stays 0 |
| No match | OK | Returns `len(nums)` |
| Mutating while iterating | OK | `for num in nums` reads ahead of the write index `k`, so unread slots are never overwritten |
| Style | Nit | `k` could be `write_idx` |

No bugs found. It is already the optimal O(n) time, O(1) space approach.

## Complexity

| | Time | Space |
|---|---|---|
| Brute force | O(n) | O(n) |
| Two pointers | O(n) | O(1) |
