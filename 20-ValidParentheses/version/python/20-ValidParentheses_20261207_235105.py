# Last updated: 12/7/2026, 11:51:05 PM
1class Solution:
2    def isValid(self, s: str) -> bool:
3        brackets = {
4            "}": "{",
5            ")":"(",
6            "]":"["
7        }
8
9        stack = []
10
11        for ch in s:
12            if ch in brackets:
13                if stack and stack[-1] == brackets[ch]:
14                    stack.pop()
15                else:
16                    stack.append(ch)       
17            else:
18                stack.append(ch)
19        
20        return len(stack) == 0