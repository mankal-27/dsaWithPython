# Set Matrix Zeroes

## Problem Statement

| Item | Detail |
|---|---|
| Input | `m x n` integer matrix |
| Output | If an element is `0`, set its entire row and column to `0`, **in place** |
| Example 1 | `[[1,1,1],[1,0,1],[1,1,1]]` → `[[1,0,1],[0,0,0],[1,0,1]]` |
| Example 2 | `[[0,1,2,0],[3,4,5,2],[1,3,1,5]]` → `[[0,0,0,0],[0,4,5,0],[0,3,1,0]]` |
| Constraints | `1 <= m, n <= 200` (LeetCode 73) |

## Approaches

| | Brute Force | Better (your approach) | Optimized |
|---|---|---|---|
| Idea | Copy matrix; for each zero in the copy, zero its row and column in the original | Sets of zero rows / zero columns, then fill | Use first row and first column as the markers |
| Time | O(m·n·(m+n)) | O(m·n) | O(m·n) |
| Space | O(m·n) | O(m + n) | O(1) |
| Explanation | Need the copy so newly written zeros don't trigger more zeroing | Two passes: collect, then apply | Save whether first row/col had a zero, mark in them, apply on inner cells, then fix first row/col |

## Dry Run (Optimized)

`matrix = [[0,1,2,0],[3,4,5,2],[1,3,1,5]]`

| Step | Action | Matrix |
|---|---|---|
| 1 | `first_row_zero = True` (row 0 has 0), `first_col_zero = True` (col 0 has 0) | unchanged |
| 2 | Scan inner cells (r,c >= 1): no zeros, so no new markers | unchanged |
| 3 | Fill inner cells where `matrix[r][0] == 0` or `matrix[0][c] == 0`: only column 3 (marker `matrix[0][3] == 0`) | `[[0,1,2,0],[3,4,5,0],[1,3,1,0]]` |
| 4 | `first_row_zero` → zero row 0 | `[[0,0,0,0],[3,4,5,0],[1,3,1,0]]` |
| 5 | `first_col_zero` → zero col 0 | `[[0,0,0,0],[0,4,5,0],[0,3,1,0]]` |

## Bug Review of `my_sol.py`

| # | Bug | Effect | Fix |
|---|---|---|---|
| 1 | Method named `setZero` | LeetCode expects `setZeroes`; submission fails | Rename |
| 2 | No empty-matrix guard | `matrix[0]` raises `IndexError` on `[]` | `if not matrix or not matrix[0]: return` |
| 3 | O(m+n) extra space | Not a bug; just not the O(1) follow-up | Marker row/col approach |

Logic is correct.

## Complexity

| | Time | Space |
|---|---|---|
| Brute force | O(m·n·(m+n)) | O(m·n) |
| Better | O(m·n) | O(m + n) |
| Optimized | O(m·n) | O(1) |
