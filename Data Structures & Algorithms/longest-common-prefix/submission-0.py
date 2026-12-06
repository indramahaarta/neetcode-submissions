class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        ml = float('INF')
        for i in strs:
            ml = min(len(i), ml)
        
        i = 0
        while i < ml:
            for j in range(len(strs)):
                if strs[j][i] != strs[j-1][i]:
                    return strs[j][:i]
            
            i += 1
        
        return strs[0][:i]
        