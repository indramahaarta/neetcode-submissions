class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        x = []
        x.extend(nums)
        x.extend(nums)
        return x
        