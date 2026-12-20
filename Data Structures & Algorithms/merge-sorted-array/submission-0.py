class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        jump = len(nums1) - m
        for i in range(m-1, -1, -1):
            nums1[i+jump] = nums1[i]
        
        for i in range(0, jump):
            nums1[i] = 0
        
        p = 0
        l, r = jump, 0
        while l < len(nums1) and r < len(nums2):
            if nums1[l] < nums2[r]:
                nums1[p] = nums1[l]
                l += 1
            else:
                nums1[p] = nums2[r]
                r += 1
            
            p += 1
        
        while l < len(nums1):
            nums1[p] = nums1[l]
            l += 1
            p += 1
        
        while r < len(nums2):
            nums1[p] = nums2[r]
            r += 1
            p += 1
        

        