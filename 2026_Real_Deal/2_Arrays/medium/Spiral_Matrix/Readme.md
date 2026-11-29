# Spiral Matrix

## Problem Statement

| Item | Detail |
|---|---|
| Input | `m x n` matrix |
| Output | All elements in spiral order (clockwise, starting top-left) |
| Example 1 | `[[1,2,3],[4,5,6],[7,8,9]]` → `[1,2,3,6,9,8,7,4,5]` |
| Example 2 | `[[1,2,3,4],[5,6,7,8],[9,10,11,12]]` → `[1,2,3,4,8,12,11,10,9,5,6,7]` |
| Constraints | `1 <= m, n <= 10` (LeetCode 54) |

## Approaches

| | Brute Force (Visited grid) | Optimized (Boundaries) |
|---|---|---|
| Idea | Move right/down/left/up; turn when next cell is out of bounds or visited | Keep `top, bottom, left, right`; peel one layer per loop, shrinking each boundary after its pass |
| Time | O(m·n) | O(m·n) |
| Space | O(m·n) visited grid | O(1) extra (besides output) |
| Explanation | Simple to reason about, extra memory | Guards `top <= bottom` / `left <= right` stop double-counting on single row/column layers |

## Dry Run (Boundaries)

`matrix = [[1,2,3],[4,5,6],[7,8,9]]`

| Step | top,bottom,left,right | Pass | Appended |
|---|---|---|---|
| 1 | 0,2,0,2 | left→right on row 0 | 1,2,3 |
| 2 | 1,2,0,2 | top→bottom on col 2 | 6,9 |
| 3 | 1,2,0,1 | right→left on row 2 | 8,7 |
| 4 | 1,1,0,1 | bottom→top on col 0 | 4 |
| 5 | 1,1,1,1 | left→right on row 1 | 5 |
| 6 | 2,1,1,1 | top > bottom, loop ends | — |

Result: **[1,2,3,6,9,8,7,4,5]**

## Bug Review of `my_sol.py`

| # | Bug | Effect | Fix |
|---|---|---|---|
| 1 | Loop condition `left < right` | Single remaining column is skipped: `[[1],[2],[3]]` → `[]`; center column of odd-width matrices lost | Use `left <= right` |
| 2 | `return result` indented inside the `while` | Returns after the first layer only | Dedent so it runs after the loop |

## Complexity

| | Time | Space |
|---|---|---|
| Brute force | O(m·n) | O(m·n) |
| Optimized | O(m·n) | O(1) |
