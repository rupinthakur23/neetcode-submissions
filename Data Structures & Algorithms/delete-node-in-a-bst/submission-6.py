# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:

        def dfs(root, key):
            if not root:
                return None
            if root.val > key:
                root.left = dfs(root.left, key)
            elif root.val < key:
                root.right = dfs(root.right, key)
            else:
                if not root.right:
                    return root.left
                elif not root.left:
                    return root.right
                else:
                    minVal = self.findMin(root.right)
                    root.val = minVal.val
                    root.right = dfs(root.right, minVal.val)
            return root
        
        return dfs(root, key)
    
    def findMin(self, root):
        while root and root.left:
            root = root.left
        return root



        