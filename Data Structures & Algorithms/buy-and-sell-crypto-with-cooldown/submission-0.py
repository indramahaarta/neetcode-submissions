class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = {}

        def helper(i, buying):
            if i >= len(prices):
                return 0
            
            if (i, buying) in dp: return dp[(i, buying)]

            cooldown = helper(i+1, buying)
            if buying:
                buy = helper(i+1, not buying) - prices[i]
                dp[(i, buying)] = max(cooldown, buy)
            else:
                sell = helper(i+2, not buying) + prices[i]
                dp[(i, buying)] = max(cooldown, sell)
            
            return dp[(i, buying)]
        
        return helper(0, True)







        