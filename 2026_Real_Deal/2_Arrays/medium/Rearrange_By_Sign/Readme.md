# Rearrange Array Elements by Sign

## Problem Statement

| Item | Detail |
|---|---|
| Input | Array `nums` of even size `n` with `n/2` positives and `n/2` negatives (no zeros) |
| Output | Array where signs **alternate**, starting with a positive; relative order within each sign is preserved |
| Example 1 | `[3, 1, -2, -5, 2, -4]` → `[3, -2, 1, -5, 2, -4]` |
| Example 2 | `[-1, 1]` → `[1, -1]` |
| Constraints | LeetCode 2149 |

## Approaches

| | Brute Force | Optimized |
|---|---|---|
| Idea | Collect positives and negatives into two lists, then interleave them | One pass: positives go to even indices (0, 2, 4…), negatives to odd indices (1, 3, 5…) |
| Time | O(n) (two passes) | O(n) (one pass) |
| Space | O(n) for two lists + O(n) output | O(n) output only |
| Explanation | Easy to reason about | Pointers `pos_index`, `neg_index` jump by 2 so no second pass is needed |

## Dry Run (Optimized)

`nums = [3, 1, -2, -5, 2, -4]`, `pos_index = 0`, `neg_index = 1`

| Num | Sign | Placed at | pos_index | neg_index | result |
|---|---|---|---|---|---|
| 3 | + | 0 | 2 | 1 | `[3, 0, 0, 0, 0, 0]` |
| 1 | + | 2 | 4 | 1 | `[3, 0, 1, 0, 0, 0]` |
| -2 | − | 1 | 4 | 3 | `[3, -2, 1, 0, 0, 0]` |
| -5 | − | 3 | 4 | 5 | `[3, -2, 1, -5, 0, 0]` |
| 2 | + | 4 | 6 | 5 | `[3, -2, 1, -5, 2, 0]` |
| -4 | − | 5 | 6 | 7 | `[3, -2, 1, -5, 2, -4]` |

Result: **`[3, -2, 1, -5, 2, -4]`**

## Bug Review of `my_sol.py`

| Method | Verdict | Notes |
|---|---|---|
| `rearrangeArray` | Correct | Single pass, index jumps by 2. Treats 0 as negative (fine, no zeros guaranteed). Would raise `IndexError` if counts are unbalanced |
| `rearrangeArray2` | **Broken** | `nums(2 * i + 1) = neg[i]` is a call, not an index → `SyntaxError`; fix: `nums[2 * i + 1]`. Also mutates the input in place, and puts 0 in `pos` (inconsistent with method 1) |

## Complexity

| | Time | Space |
|---|---|---|
| Brute force | O(n) | O(n) |
| Optimized | O(n) | O(n) (output) |
