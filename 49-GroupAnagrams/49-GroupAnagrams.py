# Last updated: 12/5/2026, 6:47:28 PM
1class Solution:
2    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
3        anagram_map = defaultdict(list)
4
5        for word in strs:
6            char_count = [0] * 26
7            for ch in word:
8                char_count[ord(ch) - ord('a')] += 1
9            
10            anagram_map[tuple(char_count)].append(word)
11        
12        return list(anagram_map.values())