class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        hashmap = {}

        for n in nums:
            if n not in hashmap:
                hashmap[n] = 1
            else:
                hashmap[n] += 1
            
            if len(hashmap) > 2:
                k = list(hashmap.keys())
                for key in k:
                    v = hashmap[key]
                    if v == 1: del hashmap[key]
                    else: hashmap[key] -= 1
        
        for k in hashmap.keys():
            hashmap[k] = 0
        
        bound = len(nums) // 3
        for n in nums:
            if n in hashmap:
                hashmap[n] += 1

        res = []
        for k, v in hashmap.items():
            if v > bound:
                res.append(k) 
        
        return res





            

            

