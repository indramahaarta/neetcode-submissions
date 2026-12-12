class Solution:
    def removeElement(self, nums: List[int], val: int) -> List[int]:
        k = len(nums)
        i = k - 1

        j = 0
        while j <= i:
            if nums[j] == val:
                while i > j and nums[i] == val:
                    i -= 1
                nums[j], nums[i] = nums[i], nums[j]
                i -= 1

            j += 1

        return i + 1
        

        