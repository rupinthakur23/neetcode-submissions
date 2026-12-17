# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        result, stack, visted = [], [root], [False]
        if not root:
            return result
        
        while stack:
            node, flag = stack.pop(), visted.pop()

            if flag:
                result.append(node.val)
            else:
                stack.append(node)
                visted.append(True)

                if node.right:
                    stack.append(node.right)
                    visted.append(False)

                if node.left:
                    stack.append(node.left)
                    visted.append(False)
        
        return result


        
        