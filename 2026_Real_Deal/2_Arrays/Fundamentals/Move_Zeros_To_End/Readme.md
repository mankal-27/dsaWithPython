# Move Zeros To End

## Problem Statement

| Item | Detail |
|---|---|
| Input | An array `nums` of `n` integers |
| Output | `nums` with all `0`s moved to the end, in place, keeping the relative order of non-zeros |
| Example 1 | `[0, 1, 0, 3, 12]` → `[1, 3, 12, 0, 0]` |
| Example 2 | `[0, 0, 1]` → `[1, 0, 0]` |
| Example 3 | `[1, 2, 3]` → `[1, 2, 3]` |
| Constraints | Array may be empty or all zeros |

## Approaches

| | Brute Force | Optimized |
|---|---|---|
| Idea | Copy non-zeros to a temp list, write them back, fill the rest with zeros | One pointer `insert_pos`: write each non-zero forward, then fill the tail with zeros |
| Time | O(n) | O(n) |
| Space | O(n) | O(1) |
| Explanation | Easy to reason about, uses extra memory | Same passes, no extra list |

## Dry Run (Optimized)

`nums = [0, 1, 0, 3, 12]`

| Step | value | Action | insert_pos | nums |
|---|---|---|---|---|
| 1 | 0 | skip | 0 | `[0, 1, 0, 3, 12]` |
| 2 | 1 | `nums[0] = 1` | 1 | `[1, 1, 0, 3, 12]` |
| 3 | 0 | skip | 1 | `[1, 1, 0, 3, 12]` |
| 4 | 3 | `nums[1] = 3` | 2 | `[1, 3, 0, 3, 12]` |
| 5 | 12 | `nums[2] = 12` | 3 | `[1, 3, 12, 3, 12]` |
| 6 | fill | `nums[3..4] = 0` | 5 | `[1, 3, 12, 0, 0]` |

## Complexity

| | Best | Average | Worst |
|---|---|---|---|
| Brute force time | O(n) | O(n) | O(n) |
| Optimized time | O(n) | O(n) | O(n) |
| Brute force space | O(1) (no non-zeros) | O(n) | O(n) |
| Optimized space | O(1) | O(1) | O(1) |

## Bug Review of `my_sol.py`

| # | Finding | Detail |
|---|---|---|
| 1 | Typo `num[i]` | In brute force, `num` is the leftover loop int, so `num[i] = ...` raises `TypeError`; use `nums[i]` |
| 2 | Zero-fill loop indented inside the `for` | In the optimized method the `while` runs after the first element, zeroing the tail early and corrupting later reads; dedent it so it runs once after the loop |
| 3 | No return | Both return `None`; fine for in-place judges, add `return nums` if a result is expected |
| 4 | Approach | Two-phase idea (compact non-zeros, then zero-fill) is correct |

Fixed version with brute force + optimized: [solution.py](solution.py)
