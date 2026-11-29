class Solution:
    def spiral_brute(self, matrix):
        """O(m*n) time, O(m*n) space. Walk with direction vectors + visited grid."""
        if not matrix or not matrix[0]:
            return []
        rows, cols = len(matrix), len(matrix[0])
        visited = [[False] * cols for _ in range(rows)]
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # right, down, left, up
        row = col = direction = 0
        result = []
        for _ in range(rows * cols):
            result.append(matrix[row][col])
            visited[row][col] = True
            next_row = row + directions[direction][0]
            next_col = col + directions[direction][1]
            if not (0 <= next_row < rows and 0 <= next_col < cols) or visited[next_row][next_col]:
                direction = (direction + 1) % 4
                next_row = row + directions[direction][0]
                next_col = col + directions[direction][1]
            row, col = next_row, next_col
        return result

    def spiral_optimized(self, matrix):
        """O(m*n) time, O(1) extra space. Shrink four boundaries layer by layer."""
        if not matrix or not matrix[0]:
            return []
        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1
        result = []

        while top <= bottom and left <= right:
            for col in range(left, right + 1):          # left -> right
                result.append(matrix[top][col])
            top += 1

            for row in range(top, bottom + 1):          # top -> bottom
                result.append(matrix[row][right])
            right -= 1

            if top <= bottom:                           # bottom row still exists
                for col in range(right, left - 1, -1): # right -> left
                    result.append(matrix[bottom][col])
                bottom -= 1

            if left <= right:                           # left column still exists
                for row in range(bottom, top - 1, -1): # bottom -> top
                    result.append(matrix[row][left])
                left += 1
        return result
