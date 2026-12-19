class Solution:
    def validPalindrome(self, s: str) -> bool:
        def isPalidrome(l, r, used = False):
            if l >= r: return True

            if s[l] != s[r] and not used:
                return isPalidrome(l+1, r, True) or isPalidrome(l, r-1, True)
            elif s[l] == s[r]:
                return isPalidrome(l+1, r-1, used)
            
            return False
        
        return isPalidrome(0, len(s)-1)
                
        