class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adjaencyList = defaultdict(list)
        for u, v in prerequisites:
            adjaencyList[u].append(v)
        
        visited = set()
        result = []

        def dfs(node):
            if node in visited:
                return False
            
            visited.add(node)

            for nei in adjaencyList[node]:
                if not dfs(nei):
                    return False
            
            adjaencyList[node] = []
            visited.remove(node)

            if node not in result:
                result.append(node)

            return True

        for i in range(numCourses):
            if not dfs(i):
                return []
        
        return result

