class Solution:
    def addToArrayForm(self, num: List[int], k: int) -> List[int]:
        n = 0
        l = len(num)-1
        for i in range(len(num)-1, -1, -1):
            x = l - i
            n += num[i] * (10**x)
        
        n = n + k
        res = []
        while n > 0:
            res.append(n % 10)
            n = n // 10
        
        return res[::-1]
            

        
