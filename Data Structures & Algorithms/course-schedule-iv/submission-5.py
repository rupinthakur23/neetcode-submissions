class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        adjaencyList = defaultdict(list)
        courseMap = defaultdict(set)
        visited = set()
        for u, v in prerequisites:
            adjaencyList[v].append(u)
        
        def dfs(node):
            if node in visited:
                return courseMap[node]
            visited.add(node)
            for nei in adjaencyList[node]:

                courseMap[node].add(nei)
                courseMap[node] |= dfs(nei)
            return courseMap[node]
  
        for i in range(numCourses):
            dfs(i)
        
        result = [False] * len(queries)

        
        for i, val in enumerate(queries):
            result[i] = val[0] in courseMap[val[1]]
        return result

