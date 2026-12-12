class Node:
    def __init__(self, key = -1):
        self.key = key
        self.next = None

class MyHashSet:

    def __init__(self):
        self.l = [Node() for _ in range(10**4)]

    def add(self, key: int) -> None:
        md = key % 10**4

        node = self.l[md]
        while node.next:
            if node.next.key == key:
                return

            node = node.next
        
        node.next = Node(key) 

    def remove(self, key: int) -> None:
        md = key % 10**4
        node = self.l[md]

        while node and node.next and node.next.key != key:
            node = node.next
        
        if node and node.next and node.next.key == key:
            node.next = node.next.next


    def contains(self, key: int) -> bool:
        md = key % 10**4
        node = self.l[md]

        while node:
            if node.key == key:
                return True
            
            node = node.next
        
        return False
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)