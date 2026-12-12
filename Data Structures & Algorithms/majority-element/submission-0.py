class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        h = {}
        for num in nums:
            if num not in h:
                h[num] = 0
            
            h[num] += 1
        
        cm, vm = -1, -1
        for k, v in h.items():
            if v > vm:
                cm, vm = k, v
        
        return cm

        