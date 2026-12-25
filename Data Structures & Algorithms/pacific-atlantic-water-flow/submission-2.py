class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS = len(heights)
        COLS = len(heights[0])
        pacific = set()
        atlantic = set()

        def dfs(r, c, o, prevHeight):
            if r < 0 or r >= ROWS or c < 0 or c >= COLS or (r, c) in o or heights[r][c] < prevHeight:
                return
            o.add((r, c))
            sl = heights[r][c]
            
            dfs(r + 1, c, o, heights[r][c])
            dfs(r - 1, c, o, heights[r][c])
            dfs(r, c + 1, o, heights[r][c])
            dfs(r, c - 1, o, heights[r][c])
            return

        for r in range(ROWS):
            dfs(r, 0, pacific, heights[r][0])
            dfs(r, COLS - 1, atlantic, heights[r][COLS - 1])
        for c in range(COLS):
            dfs(0, c, pacific, heights[0][c])
            dfs(ROWS - 1, c, atlantic, heights[ROWS - 1][c])
        
        return [list(x) for x in pacific.intersection(atlantic)]
