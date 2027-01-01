class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        ROW, COL = len(matrix), len(matrix[0])

        dp = {}
        mx = -1

        def bfs(r, c):
            nonlocal mx, dp
            
            if (r, c) in dp:
                return dp[(r, c)]
            
            dirs = [[r+1, c], [r-1, c], [r, c+1], [r, c-1]]
            for i, j in dirs:
                if i < 0 or i >= ROW or j < 0 or j >= COL:
                    continue

                if matrix[i][j] > matrix[r][c]:
                    prev = 1 if (r, c) not in dp else dp[(r, c)]
                    dp[(r,c)]= max(prev, 1 + bfs(i, j))

                    
            mx = max(mx, dp[(r, c)] if (r, c) in dp else 1)
            
            return dp[(r, c)] if (r, c) in dp else 1
            
        for i in range(ROW):
            for j in range(COL):
                bfs(i, j)

        return mx