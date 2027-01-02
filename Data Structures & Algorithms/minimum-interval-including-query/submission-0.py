class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort()
        intervalMap = []
        i = 0
        res = {}

        for query in sorted(queries):
            while i < len(intervals) and  query >=  intervals[i][0]:
                l,r = intervals[i]
                heapq.heappush( intervalMap, [r - l + 1, r])
                i +=1

            while intervalMap and intervalMap[0][1] < query:
                heapq.heappop(intervalMap)

            res[query] = intervalMap[0][0] if intervalMap else -1

        return [res[query] for query in queries]