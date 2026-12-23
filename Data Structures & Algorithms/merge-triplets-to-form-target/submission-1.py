class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        c_triplets = []
        x, y, z = target
        max_a, max_b, max_c = -float('inf'), -float('inf'), -float('inf')
        for a, b, c in triplets:
            if a <= x and b <= y and c <= z:
                c_triplets.append([a, b, c])
        
        l = [False, False, False]
        for a, b, c, in c_triplets:
            if a == x:
                l[0] = True
            if b == y:
                l[1] = True
            if c == z:
                l[2] = True
        
        return l[0] and l[1] and l[2]

                
                

        