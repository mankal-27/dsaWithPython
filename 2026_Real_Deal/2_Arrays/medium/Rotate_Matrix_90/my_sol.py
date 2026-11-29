class Solution:
    def rotateMatrix(self, matrix):
        n = len(matrix)

        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        for row in matrix:
            row.reverse()

# BUG REVIEW: no bugs found. Transpose + reverse each row is the correct
# in-place 90° clockwise rotation (O(n^2) time, O(1) space).
# Note: my_sol.py has no trailing newline originally; matrix must be n x n.
