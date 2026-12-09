# Last updated: 12/9/2026, 1:30:35 AM
1class Solution:
2    def longestConsecutive(self, nums: list[int]) -> int:
3        nums = set(nums)
4        res = 0
5
6        for num in nums:
7            if num - 1 not in nums:
8                count = 1
9                while num + count in nums:
10                    count += 1
11                res = max(count, res)
12        
13        return res