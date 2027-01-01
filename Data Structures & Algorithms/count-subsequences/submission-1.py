class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        dp = {}
        def helper(i, j):
            if j >= len(t):
               return 1

            if i >= len(s):
                return 0
            
            if (i, j) in dp: return dp[(i, j)]
            
            cnt = 0
            if s[i] == t[j]:
                # use
                cnt = helper(i+1, j+1)

            # not use
            cnt += helper(i+1, j)
            dp[(i, j)] = cnt
            return cnt
        
        return helper(0, 0)

        