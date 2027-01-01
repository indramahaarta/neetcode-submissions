class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        h = {}
        ans = 0

        for i in range(len(nums)):
            if i-1 >= 0:
                nums[i] = nums[i-1] + nums[i]
            
            if nums[i] == k:
                ans += 1
            
            diff = nums[i] - k
            if diff in h:
                ans += h[diff]

            if nums[i] not in h:
                h[nums[i]] = 0

            h[nums[i]] += 1
            
            # print(ans)
        
        return ans
        