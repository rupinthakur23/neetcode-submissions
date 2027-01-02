class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        meetings.sort()
        available = [i for i in range(n)]
        used = []
        count = [0] * n

        for start, end in meetings:
            while used and used[0][0] <= start:
                endTime, oldRoom = heapq.heappop(used)
                heapq.heappush(available, oldRoom)
            
            if not available:
                endTime, oldRoom = heapq.heappop(used)
                heapq.heappush(available, oldRoom)
                end = endTime + (end - start)

            room = heapq.heappop(available)
            heapq.heappush(used, [end, room])
            count[room] +=1
        return count.index(max(count))

