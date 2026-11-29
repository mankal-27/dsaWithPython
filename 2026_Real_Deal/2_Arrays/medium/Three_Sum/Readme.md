# Three Sum

## Problem Statement

| Item | Detail |
|---|---|
| Input | Integer array `nums` |
| Output | All unique triplets `[a, b, c]` with `a + b + c == 0` (indices distinct) |
| Example 1 | `[-1,0,1,2,-1,-4]` → `[[-1,-1,2],[-1,0,1]]` |
| Example 2 | `[0,1,1]` → `[]` |
| Example 3 | `[0,0,0]` → `[[0,0,0]]` |
| Constraint | No duplicate triplets in the answer (order irrelevant) |

## Approaches

| | Brute Force | Optimized (Sort + Two Pointers) |
|---|---|---|
| Idea | Check all i<j<k; store sorted tuple in a set to dedupe | Sort; fix `nums[i]`; move `left`/`right` toward each other to hit `-nums[i]` |
| Time | O(n³) | O(n²) |
| Space | O(k) for set of answers | O(1) extra (besides output / sort) |
| Explanation | Simple but too slow for n ≈ 3000 | Sum too small → `left++`; too big → `right--`; skip duplicates to avoid repeats |

## Dry Run (Optimized)

`nums = [-1,0,1,2,-1,-4]` → sorted `[-4,-1,-1,0,1,2]`

| i (fixed) | left, right | total | Action |
|---|---|---|---|
| -4 | 1, 5 (-1, 2) | -3 | <0 → left++ ... never reaches 0 |
| -1 | 2, 5 (-1, 2) | 0 | add `[-1,-1,2]`, left++, right-- |
| -1 | 3, 4 (0, 1) | 0 | add `[-1,0,1]`, pointers cross |
| -1 (i=2) | – | – | duplicate of i=1 → skip |
| 0 | – | – | fixed > 0 soon → break |

Result: `[[-1,-1,2],[-1,0,1]]`

## Complexity

| | Best | Average | Worst |
|---|---|---|---|
| Brute time | O(n³) | O(n³) | O(n³) |
| Optimized time | O(n log n) + O(n) | O(n²) | O(n²) |
| Brute space | O(1) | O(k) | O(k) |
| Optimized space | O(1) | O(1) | O(1) (+ sort/output) |

## Bug Review of `my_sol.py`

| # | Finding | Detail |
|---|---|---|
| 1 | **Missing `while left < right:` loop** | `left`/`right` are set and moved once per `i`, so only one pair is checked per fixed value. Fails `[-1,0,1,2,-1,-4]` (returns `[]`). |
| 2 | Duplicate skip for `right` missing | After a hit only `left` skips duplicates; works only because the `i` skip + `left` skip cover it, but should skip `right` too for clarity/safety. |
| 3 | Mutates input | `nums.sort()` changes the caller's list. |
| 4 | Edge cases OK | `a > 0` break and `i > 0` duplicate skip are correct. |

Fixed + restructured version (brute + optimized): [solution.py](solution.py)
