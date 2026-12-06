# Last updated: 12/6/2026, 5:03:25 PM
1class Solution:
2    def orangesRotting(self, grid: list[list[int]]) -> int:
3        nRows = len(grid)
4        nCols = len(grid[0])
5        rotten = deque()
6        fresh = 0
7
8        for r in range(nRows):
9            for c in range(nCols):
10                if grid[r][c] == 2:
11                    rotten.append((r, c, 0))
12                elif grid[r][c] == 1:
13                    fresh += 1
14
15        time = 0
16        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
17        while rotten:
18            r, c, t = rotten.popleft()
19            time = t
20
21            for dr, dc in directions:
22                nr, nc = r + dr, c + dc
23                if (0 <= nr < nRows) and (0 <= nc < nCols) and grid[nr][nc] == 1: 
24                    grid[nr][nc] = 2
25                    rotten.append((nr, nc, t + 1))
26                    fresh -= 1
27
28
29        
30        return time if fresh == 0 else -1
31
32