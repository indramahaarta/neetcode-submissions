class Solution:
    def specialArray(self, nums: List[int]) -> int:
        # answer 1 - len(nums)
        nums.sort()
        x = 1
        j = 0
        while x <= len(nums):
            while j < len(nums) and nums[j] < x:
                j += 1
            
            tot = len(nums) - j

            if x == tot:
                return x
            
            x += 1
        
        return -1

        