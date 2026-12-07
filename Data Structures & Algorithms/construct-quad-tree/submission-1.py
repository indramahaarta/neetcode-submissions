"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val=False, isLeaf=False, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':

        def divide(t, b, l, r):
            # print(t, b, l, r)
            if t < b - 1:
                gap = (b - t) // 2

                tl = divide(t, t + gap, l, l + gap)
                tr = divide(t, t + gap, l + gap, r)
                bl = divide(t + gap, b, l, l + gap)
                br = divide(t + gap, b, l + gap, r)

                # print(tl.val, tr.val, bl.val, br.val)

                canBeMerge = (tl.val == tr.val and tr.val == bl.val and bl.val == br.val) and (tl.isLeaf and tr.isLeaf and bl.isLeaf and br.isLeaf) 

                if canBeMerge:
                    return Node(tl.val, True)
                else:
                    return Node(True, False, tl, tr, bl, br)
            else:
                val = grid[t][l] == 1
                return Node(val, True)
        
        return divide(0, len(grid), 0, len(grid))



"""
[1,1,0,0]
[0,0,1,1]
[1,1,0,0]
[0,0,1,1]
"""
