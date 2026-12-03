class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        seen = set()
        perimeter = 0

        def bfs(x, y):
            nonlocal seen, perimeter
            
            if x < 0 or x >= len(grid) or y < 0 or y >= len(grid[0]) or grid[x][y] == 0:
                perimeter += 1
                return

            if (x, y) in seen:
                return
            
            seen.add((x, y))
            
            direction = [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
            for i, j in direction:
                bfs(i, j)
        
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j]:
                    bfs(i, j)

        return perimeter


        