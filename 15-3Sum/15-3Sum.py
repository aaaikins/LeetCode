# Last updated: 12/9/2026, 10:14:31 AM
1class Solution:
2    def threeSum(self, nums: list[int]) -> list[list[int]]:
3        nums.sort()
4        res = []
5
6        for i, n in enumerate(nums):
7            if n > 0:
8                break
9
10            if i > 0 and nums[i] == nums[i - 1]:
11                continue
12
13            j = i + 1
14            k = len(nums) - 1
15
16            while j < k:
17                total = n + nums[j] + nums[k]
18                if total < 0:
19                    j += 1
20                elif total > 0:
21                    k -= 1
22                else:
23                    res.append([n, nums[j], nums[k]])
24                    j += 1
25                    k -= 1
26
27                    while j < k and nums[j] == nums[j - 1]:
28                        j += 1
29        
30        return res
31
32                
33            
34            