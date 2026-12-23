class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        dirs = {(0, 1), (0, -1), (1, 0), (-1, 0)}
        # seen = set()
        # res = 0
        # def dfs(r, c):
        #     if (r, c) in seen or min(r, c) < 0 or r >= rows or c >= cols or grid[r][c] == 0:
        #         return 0
        #     res = 4
            
        #     seen.add((r, c))
        #     for dr, dc in dirs:
        #         res += dfs(r + dr, c + dc)
        #     return res
        res = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    curr_res = 4
                    for dr, dc in dirs:
                        cr = dr + r
                        cc = dc + c
                        if min(cr, cc) >= 0 and cr < rows and cc < cols and grid[cr][cc] == 1:
                            curr_res -= 1
                    res += curr_res 
        return res
