class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        h = {}
        for i in range(len(order)):
            h[order[i]] = i
        
        for i in range(1, len(words)):
            w1, w2 = words[i-1], words[i]

            if len(w1) > len(w2) and w1[:len(w2)] == w2: return False

            m = min(len(w1), len(w2))
            for j in range(m):
                if h[w1[j]] < h[w2[j]]:
                    break
                if h[w1[j]] == h[w2[j]]:
                    continue
                    
                return False

        return True
        