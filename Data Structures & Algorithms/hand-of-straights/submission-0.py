class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        hm = {}

        for h in hand:
            if h not in hm: hm[h] = 0

            hm[h] += 1
        
        for k in sorted(hm.keys()):
            val = hm[k]
            if not val: continue

            for i in range(k, groupSize+k):
                if i not in hm or hm[i] < val:
                    return False
                
                hm[i] -= val
        
        return True


        