from typing import List


class Solution:
    def set_zeroes_brute(self, matrix: List[List[int]]) -> None:
        """Copy the matrix; for every zero in the copy, zero its row and column in the original."""
        if not matrix or not matrix[0]:
            return
        rows, cols = len(matrix), len(matrix[0])
        original = [row[:] for row in matrix]
        for r in range(rows):
            for c in range(cols):
                if original[r][c] == 0:
                    for k in range(cols):
                        matrix[r][k] = 0
                    for k in range(rows):
                        matrix[k][c] = 0

    def set_zeroes_better(self, matrix: List[List[int]]) -> None:
        """The user's approach: record zero rows/cols in sets, then fill. O(m+n) space."""
        if not matrix or not matrix[0]:
            return
        rows, cols = len(matrix), len(matrix[0])
        zero_rows, zero_cols = set(), set()
        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 0:
                    zero_rows.add(r)
                    zero_cols.add(c)
        for r in range(rows):
            for c in range(cols):
                if r in zero_rows or c in zero_cols:
                    matrix[r][c] = 0

    def set_zeroes_optimized(self, matrix: List[List[int]]) -> None:
        """Use first row/column as markers; O(1) extra space."""
        if not matrix or not matrix[0]:
            return
        rows, cols = len(matrix), len(matrix[0])
        first_row_zero = any(matrix[0][c] == 0 for c in range(cols))
        first_col_zero = any(matrix[r][0] == 0 for r in range(rows))

        for r in range(1, rows):
            for c in range(1, cols):
                if matrix[r][c] == 0:
                    matrix[r][0] = 0
                    matrix[0][c] = 0

        for r in range(1, rows):
            for c in range(1, cols):
                if matrix[r][0] == 0 or matrix[0][c] == 0:
                    matrix[r][c] = 0

        if first_row_zero:
            for c in range(cols):
                matrix[0][c] = 0
        if first_col_zero:
            for r in range(rows):
                matrix[r][0] = 0


if __name__ == "__main__":
    s = Solution()
    cases = [
        ([[1, 1, 1], [1, 0, 1], [1, 1, 1]], [[1, 0, 1], [0, 0, 0], [1, 0, 1]]),
        ([[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]], [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]),
        ([[1, 2], [3, 4]], [[1, 2], [3, 4]]),
        ([[0]], [[0]]),
        ([[1, 0]], [[0, 0]]),
    ]
    for method in (s.set_zeroes_brute, s.set_zeroes_better, s.set_zeroes_optimized):
        for inp, exp in cases:
            m = [row[:] for row in inp]
            method(m)
            assert m == exp, (method.__name__, inp, m)
    print("all passed")
