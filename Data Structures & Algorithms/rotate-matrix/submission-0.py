class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)

        for r in range(n):
            p = 0
            while p < n // 2:
                matrix[r][p], matrix[r][n - 1 - p] = matrix[r][n - 1 - p], matrix[r][p]
                p += 1

        for r in range(n):
            for c in range(n - 1 - r):
                matrix[r][c], matrix[n - 1 - c][n - 1 - r] = matrix[n - 1 - c][n - 1 - r], matrix[r][c]
