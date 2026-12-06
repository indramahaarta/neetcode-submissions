# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        
        def helper(root, val):
            if not root:
                return None
            
            if root.val > val:
                root.left = helper(root.left, val)
            elif root.val < val:
                root.right = helper(root.right, val)
            else:
                if not root.left:
                    return root.right
                elif not root.right:
                    return root.left
                
                cRoot = root.right
                while cRoot.left:
                    cRoot = cRoot.left
                root.right = helper(root.right, cRoot.val)
                root.val = cRoot.val
            
            return root
        
        return helper(root, key)



        