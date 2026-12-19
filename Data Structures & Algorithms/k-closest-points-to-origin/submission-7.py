class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        minHeap = []
        result = []

        for x, y in points:
            distance = (x **2) + (y **2)
            heapq.heappush(minHeap, [distance, [x,y]])
        
        while len(result) < k:
            dist , cord = heapq.heappop(minHeap)
            result.append(cord)
        
        return result

