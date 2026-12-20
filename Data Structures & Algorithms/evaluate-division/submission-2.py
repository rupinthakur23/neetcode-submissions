class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        adjaencyList = defaultdict(list)
        for i, val in enumerate(equations):
            adjaencyList[val[0]].append((val[1], values[i]))
            adjaencyList[val[1]].append((val[0], 1 / values[i])) 
        
        def dfs(start, end):
            if start not in adjaencyList or end not in adjaencyList:
                return -1.0
            
            visited = set()
            q = deque([(start, 1.0)])

            while q:
                node, target = q.popleft()

                if node == end:
                    return target
                visited.add(node)
                
                for nei, w in adjaencyList[node]:
                    if nei not in visited:
                        q.append((nei, target * w))
            return -1.0

        result = [0.0] * len(queries)
        for i, val in enumerate(queries):
            result[i] = dfs(val[0], val[1])


        return result
