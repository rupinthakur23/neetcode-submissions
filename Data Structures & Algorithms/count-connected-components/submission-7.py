class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adjaencyList = defaultdict(list)
        for u, v in edges:
            adjaencyList[u].append(v)
            adjaencyList[v].append(u)
        result = 0
        visited = [False] * n

        def dfs(node):
            if visited[node]:
                return
            visited[node] = True

            for nei in adjaencyList[node]:
                dfs(nei)
            
            return

        for i in range(n):
            if not visited[i]:
                dfs(i)
                result +=1
        return result