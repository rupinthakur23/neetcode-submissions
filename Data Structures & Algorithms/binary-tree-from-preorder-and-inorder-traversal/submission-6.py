# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorderMap = {val:i for i, val in enumerate(inorder)}
        index = 0

        def dfs(left, right):
            nonlocal index
            if left >= right:
                return None

            rootVal = preorder[index]
            root = TreeNode(rootVal)
            index +=1

            boundary = inorderMap[rootVal]

            root.left = dfs(left, boundary)
            root.right = dfs(boundary + 1, right)

            return root
        
        return dfs(0, len(preorder))


