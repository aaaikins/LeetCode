# Last updated: 12/9/2026, 1:11:14 PM
1class Node:
2    def __init__(self, key, value):
3        self.key = key
4        self.value = value
5        self.prev = None
6        self.next = None
7
8class LRUCache:
9    def __init__(self, capacity: int):
10        self.cap = capacity
11        self.cache = {}
12
13        self.head = Node(0,0)
14        self.tail = Node(0,0)
15
16        self.head.next = self.tail
17        self.tail.prev = self.head
18    
19    def remove(self, node):
20        prev = node.prev
21        nxt = node.next
22
23        prev.next = nxt
24        nxt.prev = prev
25
26    def insert(self, node):
27        prev = self.tail.prev
28        nxt = self.tail
29
30        prev.next = node
31        nxt.prev = node
32
33        node.next = nxt
34        node.prev = prev
35    
36    def get(self, key: int) -> int:
37        if key not in self.cache:
38            return -1
39            
40        node = self.cache[key]
41        self.remove(node)
42        self.insert(node)
43
44        return node.value
45    
46
47        
48    def put(self, key: int, value: int) -> None:
49        node = Node(key, value)
50
51        if key in self.cache:
52            self.remove(self.cache[key])
53
54        self.insert(node)
55        self.cache[key] = node
56
57        if len(self.cache) > self.cap:
58            lru = self.head.next
59
60            self.remove(lru)
61            del self.cache[lru.key]
62
63
64
65        
66
67
68# Your LRUCache object will be instantiated and called as such:
69# obj = LRUCache(capacity)
70# param_1 = obj.get(key)
71# obj.put(key,value)