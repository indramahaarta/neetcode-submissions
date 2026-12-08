class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        res = 0

        for i in range(pow(2, len(nums))):
            t = i
            c = 0
            temp = 0
            while t:
                flag = t & 1 > 0
                if flag:
                    temp = temp ^ nums[c]

                t = t >> 1
                c += 1
            res += temp
    
        return res