class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        st = set()
        i = 0
        while i < k:
            if nums[i] in st:
                return True

            st.add(nums[i])
            i+=1

        while i < len(nums):
            if nums[i] in st:
                return True
            st.add(nums[i])
            st.remove(nums[i-k])
            i += 1

        return False 
        