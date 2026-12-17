class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        res = 0
        ROWS = len(grid)
        COLS = len(grid[0])
        def dfs(r, c, isIsland):
            nonlocal res
            if r < 0 or r >= ROWS or c < 0 or c >= COLS or grid[r][c] == "0":
                return
            if grid[r][c] == "1":
                grid[r][c] = 0
                if not isIsland:
                    res += 1
                dfs(r + 1, c, True)
                dfs(r - 1, c, True)
                dfs(r, c + 1, True)
                dfs(r, c - 1, True)
                return

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, False)

        return res