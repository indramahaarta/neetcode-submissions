class Node:
    def __init__(self, key = -1, val = -1):
        self.key = key
        self.val = val
        self.next = None

class MyHashMap:

    def __init__(self):
        self.l = [Node() for _ in range(10**4)]
        
    def put(self, key: int, value: int) -> None:
        md = key % (10**4)
        node = self.l[md]

        while node and node.next:
            if node.next.key == key:
                node.next.val = value
                return
            
            node = node.next
        
        node.next = Node(key, value)

    def get(self, key: int) -> int:
        md = key % (10**4)
        node = self.l[md]

        while node:
            if node.key == key:
                return node.val
            
            node = node.next
        
        return -1

    def remove(self, key: int) -> None:
        md = key % (10**4)
        node = self.l[md]

        while node and node.next:
            if node.next.key == key:
                node.next = node.next.next
                return
            
            node = node.next
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)