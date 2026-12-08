# Last updated: 12/7/2026, 9:05:38 PM
1class Solution:
2    def climbStairs(self, n: int) -> int:
3        a, b = 1, 1
4
5        for i in range(n):
6            a, b = b, a + b
7
8        return a