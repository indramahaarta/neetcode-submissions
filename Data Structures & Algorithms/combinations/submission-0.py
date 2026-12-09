class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res = []
        def combine(c, k, temp):
            if k == 0:
                res.append(temp.copy())
                return
            
            if c > n:
                return
            
            # include
            temp.append(c)
            combine(c+1, k-1, temp)
            temp.pop()

            # don't include
            combine(c+1, k, temp)
        
        combine(1, k, [])
        return res
        