# Leaders in an Array

## Problem Statement

| Item | Detail |
|---|---|
| Input | Array `nums` of size `n` |
| Output | All **leaders**: elements strictly greater than every element to their right (the last element is always a leader) |
| Order | Left-to-right order of appearance in the array |
| Example 1 | `[16, 17, 4, 3, 5, 2]` → `[17, 5, 2]` |
| Example 2 | `[1, 2, 3, 4, 0]` → `[4, 0]` |
| Example 3 | `[5, 5, 5]` → `[5]` (equal is not greater) |

## Approaches

| | Brute Force | Optimized (Right-to-Left Scan) |
|---|---|---|
| Idea | For each `i`, check every `j > i`; if none is `>= nums[i]`, it is a leader | Walk from the right, track the running max; a new strict max is a leader. Reverse at the end |
| Time | O(n²) | O(n) |
| Space | O(1) extra (output aside) | O(1) extra (output aside) |
| Explanation | Direct from the definition | An element is a leader iff it beats the max of everything to its right |

## Dry Run (Optimized)

`nums = [16, 17, 4, 3, 5, 2]`

| i | nums[i] | max_from_right (before) | Leader? | max_from_right (after) | leaders (reverse order) |
|---|---|---|---|---|---|
| 5 | 2 | init | yes (last) | 2 | [2] |
| 4 | 5 | 2 | yes (5 > 2) | 5 | [2, 5] |
| 3 | 3 | 5 | no | 5 | [2, 5] |
| 2 | 4 | 5 | no | 5 | [2, 5] |
| 1 | 17 | 5 | yes (17 > 5) | 17 | [2, 5, 17] |
| 0 | 16 | 17 | no | 17 | [2, 5, 17] |

Reverse → **[17, 5, 2]**

## Bug Review of `my_sol.py`

| Check | Verdict | Notes |
|---|---|---|
| Empty list | OK | Returns `[]` |
| Single element | OK | Loop is skipped, returns `[x]` |
| Strict vs. equal | OK | Uses `>`, so `[5, 5, 5]` → `[5]` |
| Order | OK | Reversed at the end to restore left-to-right order |
| Input mutation | OK | Does not modify `nums` |
| Style | Nit | Variable `leader` holds many values, so `leaders` is clearer |

No bugs found. The solution is correct, O(n) time and O(1) extra space.

## Complexity

| | Time | Space |
|---|---|---|
| Brute force | O(n²) | O(1) |
| Right-to-left scan | O(n) | O(1) |
