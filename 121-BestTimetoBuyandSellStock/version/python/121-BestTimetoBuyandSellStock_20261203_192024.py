# Last updated: 12/3/2026, 7:20:24 PM
1class Solution:
2    def maxProfit(self, prices: list[int]) -> int:
3        max_profit = 0
4        lowest = prices[0]
5        for p in prices:
6            if p < lowest:
7                lowest = p
8            profit = p - lowest
9            max_profit = max(max_profit, profit)
10
11
12        return max_profit