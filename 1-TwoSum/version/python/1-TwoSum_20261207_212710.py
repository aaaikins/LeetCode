# Last updated: 12/7/2026, 9:27:10 PM
1class Solution:
2    def twoSum(self, nums: list[int], target: int) -> list[int]:
3        seen = {}
4
5        for i, n in enumerate(nums):
6            diff = target - n
7
8            if diff in seen:
9                return [seen[diff], i]
10            else:
11                seen[n] = i
12        
13        