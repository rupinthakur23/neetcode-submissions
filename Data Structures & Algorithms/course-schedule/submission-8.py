class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        courseMap = defaultdict(list)
        for u,v in prerequisites:
            courseMap[u].append(v)
        visited = set()

        def dfs(course):
            if course in visited:
                return False
            
            visited.add(course)

            for nei in courseMap[course]:
                if not dfs(nei):
                    return False
            
            visited.remove(course)
            courseMap[course] = []
            return True
  
        for i in range(numCourses):
            if not dfs(i):
                return False
        return True