class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mn = float('inf')
        tot = 0
        for i in range(len(prices)):
            if prices[i] < mn:
                mn = prices[i]
            else:
                tot += prices[i] - mn
                mn = prices[i]
        
        return tot


        