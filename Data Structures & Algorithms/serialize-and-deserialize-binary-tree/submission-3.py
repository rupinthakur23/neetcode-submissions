# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        self.result = []

        def preorder(root):
            if not root:
                self.result.append(str(None))
                return
 
            self.result.append(str(root.val))

            preorder(root.left)
            preorder(root.right)
        preorder(root)
        return ','.join(self.result)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        values = data.split(',')
        self.index = 0

        def treeCreation():
            if values[self.index] == 'None':
                self.index  +=1
                return None

            root = TreeNode(int(values[self.index]))
            self.index  +=1
            root.left = treeCreation()
            root.right = treeCreation()

            return root

        return treeCreation()








