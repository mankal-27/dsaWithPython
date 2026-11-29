# Rotate Matrix 90° Clockwise

## Problem Statement

| Item | Detail |
|---|---|
| Input | `n x n` matrix |
| Output | Matrix rotated 90° clockwise, **in place** |
| Example 1 | `[[1,2,3],[4,5,6],[7,8,9]]` → `[[7,4,1],[8,5,2],[9,6,3]]` |
| Example 2 | `[[1,2],[3,4]]` → `[[3,1],[4,2]]` |
| Constraints | `1 <= n <= 20` (LeetCode 48) |

## Approaches

| | Brute Force (Extra matrix) | Optimized (Transpose + Reverse) |
|---|---|---|
| Idea | Element at `(i, j)` moves to `(j, n-1-i)` in a new matrix, then copy back | Swap `(i, j)` with `(j, i)` for `j > i`, then reverse every row |
| Time | O(n²) | O(n²) |
| Space | O(n²) | O(1) |
| Explanation | Direct from the index mapping, easy to verify | Rotation = transpose then horizontal flip; done fully in place |

## Dry Run (Optimized)

`matrix = [[1,2,3],[4,5,6],[7,8,9]]`

| Step | Action | Matrix |
|---|---|---|
| 1 | Swap (0,1)↔(1,0) | `[[1,4,3],[2,5,6],[7,8,9]]` |
| 2 | Swap (0,2)↔(2,0) | `[[1,4,7],[2,5,6],[3,8,9]]` |
| 3 | Swap (1,2)↔(2,1) | `[[1,4,7],[2,5,8],[3,6,9]]` |
| 4 | Reverse each row | `[[7,4,1],[8,5,2],[9,6,3]]` |

## Bug Review of `my_sol.py`

| # | Bug | Effect | Fix |
|---|---|---|---|
| — | None found | Transpose (`j` starts at `i+1`, so no double swap) + row reverse is correct | — |

## Complexity

| | Time | Space |
|---|---|---|
| Brute force | O(n²) | O(n²) |
| Optimized | O(n²) | O(1) |
