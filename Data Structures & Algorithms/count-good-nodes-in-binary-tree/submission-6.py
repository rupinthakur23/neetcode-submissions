# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        result = 0
        
        def dfs(root, target):
            nonlocal result
            if not root:
                return
            
            dfs(root.left, max(root.val, target))
            dfs(root.right, max(root.val, target))

            if root.val >= target:
                result +=1
        
        dfs(root, float('-inf'))

        return result