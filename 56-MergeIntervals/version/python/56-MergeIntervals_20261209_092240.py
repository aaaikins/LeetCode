# Last updated: 12/9/2026, 9:22:40 AM
1class Solution:
2    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
3        intervals.sort()
4        new_intervals = [intervals[0]]
5
6        for s, e in intervals[1:]:
7            if s <= new_intervals[-1][-1]:
8                new_intervals[-1][-1] = max(new_intervals[-1][-1], e)
9            else:
10                new_intervals.append([s, e])
11        
12        return new_intervals