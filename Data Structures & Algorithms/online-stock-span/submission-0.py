class StockSpanner:

    def __init__(self):
        self.s = []

    def next(self, price: int) -> int:
        temp = []
        while self.s and self.s[-1] <= price:
            temp.append(self.s.pop())
        
        ans = len(temp) + 1
        while temp:
            self.s.append(temp.pop())
        self.s.append(price)
        return ans
        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)