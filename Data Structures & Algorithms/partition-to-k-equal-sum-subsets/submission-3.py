class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        nums.sort(reverse=True)
        visited = [False] * len(nums)
        
        s = sum(nums)
        if s % k != 0: return False
        target = s // k

        def helper(i, k, curSum):
            if k == 0:
                return True

            if curSum == target:
                return helper(0, k-1, 0)
            
            for j in range(i, len(nums)):
                if visited[j]:
                    continue

                val = nums[j]
                if val + curSum > target:
                    continue
                
                # used
                visited[j] = True
                if helper(j+1, k, val + curSum):
                    return True
                visited[j] = False
            
            return False
        
        return helper(0, k, 0)
            
                
        