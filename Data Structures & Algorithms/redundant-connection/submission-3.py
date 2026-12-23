class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        rank = {i:0 for i in range(1, len(edges) + 1)}
        par = {i:i for i in range(1, len(edges) + 1)}

        def rankFind(node):
            p = par[node]

            while p != par[p]:
                par[p] = par[par[p]]
                p = par[p] 
            return p

        def unionFind(node1, node2):
            par1, par2 = rankFind(node1), rankFind(node2)

            if par1 == par2:
                return False
            
            if rank[par1] > rank[par2]:
                par[par2] = par1
            elif rank[par1] < rank[par2]:
                par[par1] = par2
            else:
                par[par1] = par2
                rank[par2] +=1
            return True

        for u, v in edges:
            if not unionFind(u,v):
                return [u,v]

        