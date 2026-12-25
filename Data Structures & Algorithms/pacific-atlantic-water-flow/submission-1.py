class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS = len(heights)
        COLS = len(heights[0])
        pacific = set()
        atlantic = set()

        def dfs(r, c, o):
            if r < 0 or r >= ROWS or c < 0 or c >= COLS or (r, c) in o:
                return
            o.add((r, c))
            sl = heights[r][c]

            if r + 1 < ROWS and heights[r + 1][c] >= sl:
                dfs(r + 1, c, o)
            if r - 1 >= 0 and heights[r - 1][c] >= sl:
                dfs(r - 1, c, o)
            if c + 1 < COLS and heights[r][c + 1] >= sl:
                dfs(r, c + 1, o)
            if c - 1 >= 0 and heights[r][c - 1] >= sl:
                dfs(r, c - 1, o)
            return

        for r in range(ROWS):
            dfs(r, 0, pacific)
        for c in range(COLS):
            dfs(0, c, pacific)

        for r in range(ROWS):
            dfs(r, COLS - 1, atlantic)
        for c in range(COLS):
            dfs(ROWS - 1, c, atlantic)
        
        return [list(x) for x in pacific.intersection(atlantic)]
