# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        opt = []
        def helper(root):
            if not root:
                return
            
            nonlocal opt
            helper(root.left)
            opt.append(root.val)
            helper(root.right)
        
        helper(root)
        return opt