# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        result = float('-inf')
        
        def dfs(root):
            nonlocal result
            if not root:
                return 0

            leftMax = max(dfs(root.left), 0)
            rightMax = max(dfs(root.right), 0)

            result = max(result, root.val + leftMax + rightMax)

            return max(root.val + leftMax, root.val + rightMax)

        dfs(root)
        return result