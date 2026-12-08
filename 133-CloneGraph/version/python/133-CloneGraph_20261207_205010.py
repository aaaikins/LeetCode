# Last updated: 12/7/2026, 8:50:10 PM
1"""
2# Definition for a Node.
3class Node:
4    def __init__(self, val = 0, neighbors = None):
5        self.val = val
6        self.neighbors = neighbors if neighbors is not None else []
7"""
8
9from typing import Optional
10class Solution:
11    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
12        oldToNew = {}
13
14        def dfs(node):
15            if not node:
16                return 
17            if node in oldToNew:
18                return oldToNew[node]
19            
20            copy = Node(node.val)
21            oldToNew[node] = copy
22            
23            for nei in node.neighbors:
24                oldToNew[node].neighbors.append(dfs(nei))
25
26            return copy
27
28
29        return dfs(node)
30        