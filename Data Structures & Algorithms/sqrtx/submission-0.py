class Solution:
    def mySqrt(self, x: int) -> int:

        def binSearch(l, r):
            if l > r:
                return r
            
            m = (l + r)//2
            if m*m == x:
                return m
            elif x < m*m:
                return binSearch(l, m-1)
            else:
                return binSearch(m+1, r)
        
        return binSearch(0, x)
        