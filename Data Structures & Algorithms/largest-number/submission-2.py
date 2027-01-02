class Item:
    def __init__(self, val: str):
        self.val = val
    
    def __lt__(self, other):
        return self.val + other.val < other.val + self.val
    
    def __gt__(self, other):
        return self.val + other.val > other.val + self.val
    
    def __eq__(self, other):
        return self.val + other.val == other.val + self.val
        
class Solution:
    def largestNumber(self, nums: List[int]) -> str:
        for i in range(len(nums)):
            nums[i] = Item(str(nums[i]))
        
        nums.sort(reverse=True)

        s = ""
        for num in nums:
            s += num.val
        
        while s and len(s) > 1 and s[0] == "0":
            s = s[1:]
        
        return s

        