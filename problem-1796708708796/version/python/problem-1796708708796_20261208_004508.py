# Last updated: 12/8/2026, 12:45:08 AM
1class Solution:
2    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
3        n = len(grid)
4
5        if grid[0][0] == 1 or grid[n-1][n-1] == 1:
6            return -1
7
8        q = deque([(0, 0, 1)])
9        grid[0][0] = 1
10
11        directions = [(0, 1), (0, -1), (1, 0), (-1, 0),
12                      (-1, -1), (-1, 1), (1, -1), (1, 1)]
13
14        while q:
15            x, y, d = q.popleft()
16            # grid[x][y] = 1
17
18            if x == n - 1 and y == n - 1:
19                return d
20
21            for dx, dy in directions:
22                nx, ny = x + dx, y + dy
23
24                if (0 <= nx < n) and (0 <= ny < n) and grid[nx][ny] == 0:
25                    q.append((nx, ny, d + 1))
26                    grid[nx][ny] = 1
27                    
28
29        
30        return -1