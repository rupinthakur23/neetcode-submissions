class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)
        maxHeap= [-val for val in counts.values()]
        heapq.heapify(maxHeap)
        time = 0
        queue = deque()

        while queue or maxHeap:
            time +=1

            if not maxHeap:
                time = queue[0][1]

            if maxHeap:
                cnt = heapq.heappop(maxHeap)
                cnt +=1
                if cnt < 0:
                    queue.append([cnt, time + n])
            
            if queue and queue[0][1] == time:
                heapq.heappush(maxHeap, queue.popleft()[0])
        
        return time


