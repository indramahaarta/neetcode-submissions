class MyStack:

    def __init__(self):
        self.i = deque([])
        self.j = deque([])

    def push(self, x: int) -> None:
        self.i.append(x)

    def pop(self) -> int:
        while len(self.i) > 1:
            head = self.i.popleft()
            self.j.append(head)
        
        x = self.i.popleft()

        while len(self.j):
            head = self.j.popleft()
            self.i.append(head)
        return x

    def top(self) -> int:
        return self.i[-1]
        

    def empty(self) -> bool:
        return len(self.i) == 0


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()