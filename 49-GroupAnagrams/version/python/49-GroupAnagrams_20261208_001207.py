# Last updated: 12/8/2026, 12:12:07 AM
1class Solution:
2    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
3        anagrams = defaultdict(list)
4
5        for word in strs:
6            char_count = [0] * 26
7            for ch in word:
8                char_count[ord(ch) - 97] += 1
9
10            anagrams[tuple(char_count)].append(word)
11        
12        return list(anagrams.values())