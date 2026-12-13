class Solution:
    def reverse(self, x: int) -> int:
        isNegative = x < 0
        if isNegative:
            x *= -1
        
        new = 0
        while x > 0:
            md = x % 10
            x = x // 10
            new = new * 10 + md
        
        if new > 2**31:
            return 0

        return new if not isNegative else new * -1
        