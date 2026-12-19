class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        minHeap = [[cap, profit] for cap, profit in zip(capital, profits)]
        heapq.heapify(minHeap)
        result, elements = w, 0
        maxHeap = []

        for _ in range(k):
            while minHeap and result >= minHeap[0][0]:
                cap, prof = heapq.heappop(minHeap)
                heapq.heappush(maxHeap, -prof)
            if not maxHeap:
                return result

            result += -heapq.heappop(maxHeap)

        return result
            
