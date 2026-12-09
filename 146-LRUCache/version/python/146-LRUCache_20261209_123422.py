# Last updated: 12/9/2026, 12:34:22 PM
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
17        self.cache[key] = value
18        self.cache.move_to_end(key)
19        
20
21        if len(self.cache) > self.cap:
22            self.cache.popitem(last=False)
23        
24
25
26# Your LRUCache object will be instantiated and called as such:
27# obj = LRUCache(capacity)
28# param_1 = obj.get(key)
29# obj.put(key,value)