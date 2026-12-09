# Last updated: 12/9/2026, 2:10:00 PM
1class Solution:
2    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
3        # Step 1: Initialize all sources
4        q = deque()
5        m = len(mat)
6        n = len(mat[0])
7
8        for r in range(m):
9            for c in range(n):
10                if mat[r][c] == 0:
11                    q.append((r, c, 0))
12                else:
13                    mat[r][c] = -1
14        
15        directions = [[0, 1], [1, 0], [-1, 0], [0, -1]]
16        
17        while q:
18            r, c, d = q.popleft()
19
20            for dr, dc in directions:
21                nr, nc = r + dr, c + dc
22
23                if (0 <= nr < m) and (0 <= nc < n) and mat[nr][nc] == -1:
24                    mat[nr][nc] = d + 1
25                    q.append((nr, nc, d + 1))
26        
27        return mat