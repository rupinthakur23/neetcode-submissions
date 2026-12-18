class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adjaencyList = defaultdict(list)
        for u,v in edges:
            adjaencyList[u].append(v)
            adjaencyList[v].append(u)
        visited = set()

        def dfs(edge, par):
            if edge in visited:
                return False
            visited.add(edge)

            for nei in adjaencyList[edge]:
                if nei == par:
                    continue
                if not dfs(nei, edge):
                    return False
            return True
                

        return dfs(0, -1) and len(visited) == n
        return True