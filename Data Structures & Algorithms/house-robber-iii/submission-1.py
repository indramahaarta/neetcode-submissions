# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        memo = {}
        def helper(root: Optional[TreeNode], take: bool) -> int:
            if not root:
                return 0
            
            if (root, take) in memo:
                return memo[(root, take)]

            valL, valR = 0, 0
            # take
            if not take:
                valL += root.val
                valL += helper(root.left, True)
                valL += helper(root.right, True)
            
            # not take
            valR += helper(root.left, False)
            valR += helper(root.right, False)

            memo[(root, take)] = max(valL, valR)
            return memo[(root, take)]
        
        return helper(root, False)

            
            

