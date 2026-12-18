class StockSpanner:

    def __init__(self):
        self.s = []
        self.ctr = 0

    def next(self, price: int) -> int:
        self.ctr += 1
        temp = (price, self.ctr)
        while self.s and self.s[-1][0] <= price:
            self.s.pop()
        
        x = 0
        if self.s:
            x = self.s[-1][1]
        
        ans = self.ctr - x
        self.s.append(temp)
        return ans
        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)