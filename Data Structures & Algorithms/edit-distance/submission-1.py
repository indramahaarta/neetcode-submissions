class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        dp = {}
        def helper(i, j):
            nonlocal dp

            if j == len(word2):
                return len(word1) - i
            
            if i == len(word1):
                return len(word2) - j
            
            if (i, j) in dp: return dp[(i, j)]
            
            res = float('inf')
            if word1[i] == word2[j]:
                res = min(res, helper(i+1, j+1))
            else:
                # replace
                res = min(res, helper(i+1, j+1) + 1)

                # remove
                res = min(res, helper(i+1, j) + 1)

                # insert
                res = min(res, helper(i, j+1) + 1)
            
            dp[(i,j)] = res
            return dp[(i, j)]
        
        return helper(0, 0)
        