class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = []
        h = {}

        for num in nums:
            if num not in h:
                h[num] = 0
            
            h[num] += 1

        def helper(temp, h):
            nonlocal res
            
            if len(temp) == len(nums):
                res.append(temp.copy())
                return

            for k, v in h.items():
                if v <= 0:
                    continue

                temp.append(k)
                h[k] -= 1
                helper(temp, h)
                h[k] += 1
                temp.pop()
            
            return
        
        helper([], h)
        return res

        