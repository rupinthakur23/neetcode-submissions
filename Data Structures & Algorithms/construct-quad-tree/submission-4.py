"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val=False, isLeaf=False, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        def quadTree(gridLen, r, c):
            isLeaf = True

            for i in range( gridLen):
                for j in range( gridLen):
                    if grid[r][c] != grid[i + r][j + c]:
                        isLeaf = False
                        break
            
            if isLeaf:
                return Node(grid[r][c], isLeaf)
            
            n = gridLen // 2

            topLeft = quadTree(n, r, c)
            topRight = quadTree(n, r, c + n)
            bottomLeft = quadTree(n, r + n, c)
            bottomRight = quadTree(n, r + n, c + n)

            return Node(grid[r][c], isLeaf, topLeft, topRight, bottomLeft, bottomRight)


        return quadTree(len(grid),0,0)
