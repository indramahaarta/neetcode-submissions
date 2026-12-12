class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:

        def mergeSort(nums, l, r):
            if l == r:
                return

            m = (l + r) // 2

            mergeSort(nums, l, m)
            mergeSort(nums, m+1, r)

            merge(nums, l, m, r)
        
        def merge(nums, l, m, r):
            l1, l2, r1, r2 = l, m, m+1, r
            arrL, arrR = nums[l1: l2+1], nums[r1: r2+1]

            i, j = 0, 0
            while i < len(arrL) and j < len(arrR):
                if arrL[i] < arrR[j]:
                    nums[l] = arrL[i]
                    i += 1
                else:
                    nums[l] = arrR[j]
                    j += 1
                
                l += 1
            
            while i < len(arrL):
                nums[l] = arrL[i]
                i += 1
                l += 1

            while i < len(arrL) and j < len(arrR):
                nums[l] = arrR[j]
                j += 1
                l += 1
        
        mergeSort(nums, 0, len(nums) - 1)
        return nums



        