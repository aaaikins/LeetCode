# Last updated: 12/5/2026, 11:16:32 PM
1class Solution:
2    def lengthOfLongestSubstring(self, s: str) -> int:
3        visited = set()
4        l = 0 
5
6        max_len = 0
7
8        for r in range(len(s)):
9            
10            while s[r] in visited:
11                visited.remove(s[l])
12                l += 1
13            visited.add(s[r])
14            max_len = max(max_len, r -l + 1)
15            
16            
17        print(visited)
18        return max_len