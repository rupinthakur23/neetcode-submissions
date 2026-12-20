class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        trustMap = defaultdict(int)

        for u, v in trust:
            trustMap[u] -=1
            trustMap[v] +=1
        
        
        for i in range(1, n + 1):
            print(trustMap[i])
            if trustMap[i] == (n - 1):
                return i
        return -1