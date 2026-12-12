class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        def quickSort(nums, l, r):
            if l >= r:
                return

            i = l - 1
            for j in range(l, r):
                if nums[j] < nums[r]:
                    i += 1
                    nums[i], nums[j] = nums[j], nums[i]
            
            nums[i+1], nums[r] = nums[r], nums[i+1]

            quickSort(nums, l, i)
            quickSort(nums, i + 2, r)


        
        quickSort(nums, 0, len(nums) - 1)
        