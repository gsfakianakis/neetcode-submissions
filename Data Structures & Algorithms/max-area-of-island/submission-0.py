class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0

        rows, cols = len(grid), len(grid[0])
        islands = 0
        max_area = 0

        def dfs(r, c):
            if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == 0:
                return 0
            grid[r][c] = 0
            a_top = dfs(r - 1, c)  # top
            a_bottom = dfs(r + 1, c)  # bottom
            a_right = dfs(r, c + 1)  # right
            a_left = dfs(r, c - 1)  # left
            return a_top + a_bottom + a_right + a_left +1

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    islands += 1
                    area = dfs(r, c)
                    max_area = max(max_area, area)

        return max_area
