# Two Sum

## Problem Statement

| Item | Detail |
|---|---|
| Input | Array `nums`, integer `target` |
| Output | Indices `[i, j]` (i != j) with `nums[i] + nums[j] == target` |
| Example 1 | `[2, 7, 11, 15], 9` → `[0, 1]` |
| Example 2 | `[3, 2, 4], 6` → `[1, 2]` |
| Constraints | Exactly one solution exists; same element can't be used twice (LeetCode 1) |

## Approaches

| | Brute Force | Optimized (Hash Map) |
|---|---|---|
| Idea | Check every pair `(i, j)` | For each value, look up `target - value` among previously seen values |
| Time | O(n²) | O(n) |
| Space | O(1) | O(n) |
| Explanation | Simple, slow | Trades memory for a single pass; O(1) average lookup |

## Dry Run (Hash Map)

`nums = [2, 7, 11, 15]`, `target = 9`

| i | num | complement | map before | Action |
|---|---|---|---|---|
| 0 | 2 | 7 | {} | not found, store `2→0` |
| 1 | 7 | 2 | {2:0} | found → return `[0, 1]` |

## Bug Review of `my_sol.py`

| Line | Issue | Fix |
|---|---|---|
| `return [hashmap[complement, i]]` | Brackets misplaced: `hashmap[complement, i]` indexes with the tuple `(complement, i)` → `KeyError`; also wraps result in an extra list | `return [hashmap[complement], i]` |

Approach (one-pass hash map, check before insert) is correct.

## Complexity

| | Time | Space |
|---|---|---|
| Brute force | O(n²) | O(1) |
| Hash map | O(n) | O(n) |
