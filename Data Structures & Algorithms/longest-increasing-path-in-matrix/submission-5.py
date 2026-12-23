class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        rows, cols = len(matrix), len(matrix[0])
        dirs = {(1, 0), (-1, 0), (0, 1), (0, -1)}
        cache = {}
        def find_path(r, c, prev):
            if min(r, c) < 0 or r >= rows or c >= cols or matrix[r][c] <= prev:
                return 0

            if (r, c) in cache:
                return cache[(r, c)]
            res = 0
            val = matrix[r][c]
            for dr, dc in dirs:
                res = max(res, find_path(r + dr, c + dc, val))
            res += 1
            cache[(r, c)] = res
            return res

        res = 1
        for r in range(rows):
            for c in range(cols):
                res = max(res, find_path(r, c, float('-inf')))
        return res
