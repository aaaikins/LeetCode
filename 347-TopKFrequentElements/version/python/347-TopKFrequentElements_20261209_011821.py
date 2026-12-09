# Last updated: 12/9/2026, 1:18:21 AM
1class Solution:
2    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
3        n = len(nums)
4        count = Counter(nums)
5
6        buckets = [[] for _ in range(n + 1)]
7
8        for num, cnt in count.items():
9            buckets[cnt].append(num)
10
11        results = []
12        for i in range(n, -1, -1):
13            for n in buckets[i]:
14                results.append(n)
15            if len(results) == k:
16                return results
17        
18        return results