# Last updated: 12/9/2026, 2:31:06 PM
1class Solution:
2    def minEatingSpeed(self, piles: list[int], h: int) -> int:
3        l, r = 1, max(piles)
4        res = r
5
6        while l <= r:
7            m = (l + r) // 2
8            hours = 0
9
10            for p in piles:
11                hours += math.ceil(p/ m)
12            
13            if hours > h:
14                l = m + 1
15            else:
16                res = min(res, m)
17                r = m - 1
18        
19        return res