# Last updated: 12/9/2026, 12:32:00 PM
1class LRUCache:
2
3    def __init__(self, capacity: int):
4        self.cap = capacity
5        self.cache = OrderedDict()
6
7    def get(self, key: int) -> int:
8        if key not in self.cache:
9            return -1
10
11        mru = self.cache[key]
12        self.cache.move_to_end(key)
13
14        return mru
15
16    def put(self, key: int, value: int) -> None:
17        if key in self.cache:
18            self.cache[key] = value
19            self.cache.move_to_end(key)
20        
21        self.cache[key] = value
22
23        if len(self.cache) > self.cap:
24            self.cache.popitem(last=False)
25        
26
27
28# Your LRUCache object will be instantiated and called as such:
29# obj = LRUCache(capacity)
30# param_1 = obj.get(key)
31# obj.put(key,value)