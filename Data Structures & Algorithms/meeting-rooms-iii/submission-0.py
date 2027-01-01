class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        meetings.sort()
        count = [0] * n
        available = [i for i in range(n)]
        used = []
        
        for start, end in meetings:
            while used and used[0][0] <= start:
                oldTime, oldRoom = heapq.heappop(used)
                heapq.heappush(available, oldRoom)
            
            if not available:
                oldTime, oldRoom = heapq.heappop(used)
                heapq.heappush(available, oldRoom)
                end = oldTime + (end - start)

            room = heapq.heappop(available)
            heapq.heappush(used, [end, room])
            count[room] +=1
        
        return count.index(max(count))
        

