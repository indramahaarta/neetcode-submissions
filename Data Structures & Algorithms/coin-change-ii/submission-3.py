class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        ans = 0

        dp = {}

        def helper(r, i):
            nonlocal dp

            if r < 0:
                return 0

            if r == 0:
                return 1
            
            if i == len(coins):
                return 0
            
            if (r, i) in dp: return dp[(r, i)]
            
            dp[(r, i)] = helper(r - coins[i], i) + helper(r, i + 1)
            
            return dp[(r, i)]
        
        return helper(amount, 0)


        