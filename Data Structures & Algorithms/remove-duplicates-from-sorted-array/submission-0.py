class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        s, f = 0, 1
        while f < len(nums):
            if nums[f] == nums[s]:
                f += 1
            else:
                nums[s+1] = nums[f]
                s += 1
                f += 1
        
        return s + 1

        