class Solution:
    def setZero(self, matrix):
        m, n = len(matrix), len(matrix[0])
        zero_rows: set[int] = set()
        zero_cols: set[int] = set()

        for r in range(m):
            for c in range(n):
                if matrix[r][c] == 0:
                    zero_rows.add(r)
                    zero_cols.add(c)

        for r in range(m):
            for c in range(n):
                if r in zero_rows or c in zero_cols:
                    matrix[r][c] = 0

# BUG REVIEW (no logic bugs; result is correct):
# 1. Method is named `setZero`; LeetCode 73 expects `setZeroes` (fails on submit).
# 2. Empty matrix / empty row -> matrix[0] raises IndexError (not in LeetCode constraints, but unguarded).
# 3. Uses O(m + n) extra space; the O(1) version reuses first row/col as markers.
