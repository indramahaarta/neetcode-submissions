class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        if len(matchsticks) < 4: return False

        s = sum(matchsticks)
        if s % 4 != 0: return False
        
        for m in matchsticks:
            if m > s // 4: return False
        
        def helper(square, c):
            if c == len(matchsticks):
                return True
            
            val = matchsticks[c]
            can = False
            for i in range(len(square)):
                if val + square[i] > s // 4:
                    continue
                
                square[i] += val
                can = can or helper(square, c+1)
                square[i] -= val

            return can
        
        return helper([0, 0, 0, 0], 0)
        