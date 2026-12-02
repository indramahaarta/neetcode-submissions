class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = {}
        def h(t, i):
            nonlocal dp
            if i > len(nums):
                return 0
            
            if i == len(nums):
                if t == target: return 1
                else: return 0
            
            if (t, i) in dp:
                return dp[(t, i)]
            
            dp[(t, i)] = h(t + nums[i], i+1) + h(t - nums[i], i+1)
            return dp[(t, i)]
        
        return h(0, 0)


        