class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1) + len(s2) != len(s3): return False

        cache = {}

        def helper(i, j):
            if i == len(s1) and j == len(s2):
                return True
            
            if (i, j) in cache: return cache[(i, j)]
            
            if j == len(s2):
                return s1[i:] == s3[i+j:]
            
            if i == len(s1):
                return s2[j:] == s3[i+j:]
            
            res = False
            if i < len(s1) and j < len(s2) and s1[i] == s3[i+j] and s2[j] == s3[i+j]:
                res = helper(i+1, j) or helper(i, j+1)
            elif i < len(s1) and s1[i] == s3[i+j]:
                res = helper(i+1, j)
            elif j < len(s2) and s2[j] == s3[i+j]:
                res = helper(i, j+1)
            
            cache[(i,j)] = res
            return cache[(i, j)]
        
        return helper(0, 0)