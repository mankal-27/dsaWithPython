# Sort 0s, 1s and 2s

## Problem Statement

| Item | Detail |
|---|---|
| Input | Array `nums` containing only `0`, `1` and `2` |
| Output | Same array sorted in ascending order, **in place** |
| Example 1 | `[2, 0, 2, 1, 1, 0]` → `[0, 0, 1, 1, 2, 2]` |
| Example 2 | `[2, 0, 1]` → `[0, 1, 2]` |
| Constraints | LeetCode 75 (Sort Colors); no built-in sort |

## Approaches

| | Brute Force | Optimized |
|---|---|---|
| Idea | Count 0s, 1s, 2s, then overwrite the array with that many of each | Dutch National Flag: `low`, `mid`, `high` pointers partition the array in one pass |
| Time | O(n) (two passes) | O(n) (one pass) |
| Space | O(1) | O(1) |
| Explanation | Simple, but needs a second pass to rewrite | `[0, low)` = 0s, `[low, mid)` = 1s, `(high, n-1]` = 2s, `[mid, high]` = unknown |

Pointer rules (optimized):

| `nums[mid]` | Action | Why |
|---|---|---|
| 0 | swap with `low`; `low++`, `mid++` | Swapped-in value from `low` is always 1 (already seen), safe to advance |
| 1 | `mid++` | Already in the correct zone |
| 2 | swap with `high`; `high--` (**no** `mid++`) | Value swapped in from `high` is unknown, must be re-examined |

## Dry Run (Optimized)

`nums = [2, 0, 2, 1, 1, 0]`, `low = 0`, `mid = 0`, `high = 5`

| Step | `nums[mid]` | Action | low | mid | high | nums |
|---|---|---|---|---|---|---|
| 1 | 2 | swap mid/high | 0 | 0 | 4 | `[0, 0, 2, 1, 1, 2]` |
| 2 | 0 | swap low/mid | 1 | 1 | 4 | `[0, 0, 2, 1, 1, 2]` |
| 3 | 0 | swap low/mid | 2 | 2 | 4 | `[0, 0, 2, 1, 1, 2]` |
| 4 | 2 | swap mid/high | 2 | 2 | 3 | `[0, 0, 1, 1, 2, 2]` |
| 5 | 1 | mid++ | 2 | 3 | 3 | `[0, 0, 1, 1, 2, 2]` |
| 6 | 1 | mid++ | 2 | 4 | 3 | `[0, 0, 1, 1, 2, 2]` |

`mid > high` → stop. Result: **`[0, 0, 1, 1, 2, 2]`**

## Bug Review of `my_sol.py`

| Method | Verdict | Notes |
|---|---|---|
| `sortZeroOneTwo` | Correct | Counting sort, in place. Any value other than 0/1 is counted as 2 (fine given constraints) |
| `sortZeroOneTwoOptimized` | Correct | Does not advance `mid` after swapping with `high`, which is the classic trap. Handles empty array |

No bugs found. Only changes in `solution.py` are naming/style and returning the array for easy testing.

## Complexity

| | Time | Space |
|---|---|---|
| Brute force | O(n) | O(1) |
| Optimized | O(n) | O(1) |
