class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        nums = [1] + nums + [1]
        dp = {}

        def bfs(l, r):
            if l > r:
                return 0
            
            if (l, r) in dp: return dp[(l, r)]

            dp[(l, r)] = 0
            for i in range(l, r+1):
                val = nums[l-1] * nums[i] * nums[r+1]
                val += bfs(l, i-1) + bfs(i+1, r)
                dp[(l, r)] = max(dp[(l, r)], val)
            
            return dp[(l, r)]
        
        return bfs(1, len(nums)-2)


        