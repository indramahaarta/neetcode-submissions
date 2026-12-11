class Solution:
    def tribonacci(self, n: int) -> int:
        if n == 0: return 0
        if n == 1: return 1
        l, m, r = 0, 1, 1
        c = 2
        while c < n:
            t = l + m + r
            l = m
            m = r
            r = t

            c += 1
        
        return r
        