class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l = max(weights)
        r = sum(weights)
    
        def check(mid):
            s = mid
            cap = 0
            for weight in weights:
                if s - weight >= 0:
                    s -= weight
                else:
                    s = mid - weight
                    cap += 1
                
                if cap >= days:
                    return False
            
            return cap < days

        cur = r
        def bs(l, r):
            nonlocal cur
            if l > r:
                return l
            
            mid = (l+r)//2
            if check(mid):
                cur = mid
                bs(l, mid-1)
            else:
                bs(mid+1, r)
        
        bs(l, r)
        return cur

            

        