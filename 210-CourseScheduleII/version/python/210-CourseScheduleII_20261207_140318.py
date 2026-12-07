# Last updated: 12/7/2026, 2:03:18 PM
1class Solution:
2    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
3        graph = {i: [] for i in range(numCourses)}
4        indegree = [0] * numCourses
5
6        for a, b in prerequisites:
7            graph[b].append(a)
8            indegree[a] += 1
9        
10        q = deque([i for i in range(numCourses) if indegree[i] == 0])
11        courses = []
12
13        while q:
14            cur = q.popleft()
15            courses.append(cur)
16
17            for nei in graph[cur]:
18                indegree[nei] -= 1
19
20                if indegree[nei] == 0:
21                    q.append(nei)
22        
23        return courses if len(courses) == numCourses else []
24
25
26
27
28
29