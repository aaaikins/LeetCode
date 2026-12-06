# Last updated: 12/6/2026, 5:12:53 PM
1class Solution:
2    def numIslands(self, grid: List[List[str]]) -> int:
3        nRows = len(grid)
4        nCols = len(grid[0])
5
6        def dfs(r, c):
7            if r < 0 or r >= nRows or c < 0 or c >= nCols or grid[r][c] == "0":
8                return 
9
10            grid[r][c] = "0"
11            dfs(r + 1, c)
12            dfs(r - 1, c)
13            dfs(r, c + 1)
14            dfs(r, c - 1)
15
16        islands = 0
17        for i in range(nRows):
18            for j in range(nCols):
19                if grid[i][j] == "1":
20                    dfs(i, j)
21                    islands += 1
22
23        return islands
24