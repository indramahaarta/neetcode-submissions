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
            
            l = n // 2
            r = n - l
            l_res = helper(x, l)
            dp[l] = l_res
            r_res = helper(x, r)
            dp[r] = r_res

            return l_res * r_res
        
        if n >= 0: return helper(x, n)
        else: return 1 / helper(x, -n)

        