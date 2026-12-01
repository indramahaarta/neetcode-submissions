class Solution:
    def myPow(self, x: float, n: int) -> float:
        dp = {}
        def helper(x, n):
            nonlocal dp
            if n == 0:
                return 1
            
            if n == 1:
                return x

            if n in dp:
                return dp[n]

            s = 1
            if n % 2 == 1: s = x
            
            l = n // 2
            res = helper(x, l)
            dp[l] = res

            return res * res * s
        
        if n >= 0: return helper(x, n)
        else: return 1 / helper(x, -n)

        