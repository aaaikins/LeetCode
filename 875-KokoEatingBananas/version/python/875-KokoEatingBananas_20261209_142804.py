# Last updated: 12/9/2026, 2:28:04 PM
1class Solution:
2    def minEatingSpeed(self, piles: list[int], h: int) -> int:
3        l, r = 1, max(piles)
4
5        while l < r:
6            m = (l + r) // 2
7            hours = 0
8
9            for p in piles:
10                hours += math.ceil(p/ m)
11            
12            if hours > h:
13                l = m + 1
14            else:
15                r = m
16        
17        return l