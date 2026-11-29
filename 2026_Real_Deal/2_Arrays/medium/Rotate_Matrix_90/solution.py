from typing import List


class Solution:
    def rotate_brute(self, matrix: List[List[int]]) -> None:
        """Copy into a new matrix using (i, j) -> (j, n-1-i), then write back."""
        size = len(matrix)
        rotated = [[0] * size for _ in range(size)]
        for row in range(size):
            for col in range(size):
                rotated[col][size - 1 - row] = matrix[row][col]
        for row in range(size):
            matrix[row] = rotated[row]

    def rotate_optimized(self, matrix: List[List[int]]) -> None:
        """Transpose in place, then reverse each row."""
        size = len(matrix)
        for row in range(size):
            for col in range(row + 1, size):
                matrix[row][col], matrix[col][row] = matrix[col][row], matrix[row][col]
        for row in matrix:
            row.reverse()


if __name__ == "__main__":
    s = Solution()
    for method in (s.rotate_brute, s.rotate_optimized):
        m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        method(m)
        assert m == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
        m = [[1, 2], [3, 4]]
        method(m)
        assert m == [[3, 1], [4, 2]]
        m = [[5]]
        method(m)
        assert m == [[5]]
    print("ok")
