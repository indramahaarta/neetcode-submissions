# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        cRoot = root
        if not cRoot:
            return TreeNode(val)

        while True:
            if val < cRoot.val:
                if cRoot.left: cRoot = cRoot.left
                else: 
                    cRoot.left = TreeNode(val)
                    break
            else:
                if cRoot.right: cRoot = cRoot.right
                else:
                    cRoot.right = TreeNode(val)
                    break
        
        return root

        