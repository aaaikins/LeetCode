# Last updated: 12/6/2026, 11:54:23 PM
1class Solution:
2    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
3        graph = {i:[] for i in range(numCourses) }
4        indegree = [0] * numCourses
5
6        for a, b in prerequisites:
7            graph[b].append(a)
8            indegree[a] += 1
9
10        q = deque([i for i in range(numCourses) if indegree[i] == 0])
11        results = []
12
13        while q:
14            cur = q.popleft()
15            results.append(cur)
16
17            for n in graph[cur]:
18                indegree[n] -= 1
19
20                if indegree[n] == 0:
21                    q.append(n)
22        
23        return len(results) == numCourses
24
25        
26
27